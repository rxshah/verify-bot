#!/usr/bin/env python3
"""verify_bot.py <agent_id> [--out report.md] [--root DIR] [--chief-id ID]
Static, read-only checks of one Grok Bot profile. Prints PASS/FAIL/WARN/MANUAL lines
with profile.json:line evidence (line = line inside the description text).
Exit code 1 if any FAIL. Never writes anywhere except --out."""
import argparse, json, os, re, sys, glob, datetime

PSTACK = {
    "sharpen", "unslop", "interrogate", "poteto-mode",
    "create-verification-skill", "maintain-verification-skill",
}

def parse_args():
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("agent_id")
    p.add_argument("--out", default=None)
    p.add_argument(
        "--root",
        default=os.environ.get("AGENT_DATA") or None,
        help="agent-data directory (the directory that contains agents/). Or set AGENT_DATA.",
    )
    p.add_argument(
        "--chief-id",
        default=os.environ.get("CHIEF_OF_STAFF_ID") or None,
        help="chief-of-staff bot id that profiles should name. Or set CHIEF_OF_STAFF_ID.",
    )
    return p.parse_args()

out = []
def say(status, check, msg, ev=""):
    out.append(f"{status} [{check}] {msg}" + (f"  ({ev})" if ev else ""))
def find(lines, pat, flags=re.I):
    return [i + 1 for i, l in enumerate(lines) if re.search(pat, l, flags)]
def ev(f, nums):
    return f"{f}:desc L" + ",".join(map(str, nums[:5])) if nums else ""

def main():
    args = parse_args()
    aid = args.agent_id
    if not args.root:
        print("FAIL [doctor] set --root or AGENT_DATA to the agent-data directory (the directory that contains agents/)")
        sys.exit(2)
    ROOT = args.root.rstrip("/")
    chief = args.chief_id
    d = f"{ROOT}/agents/{aid}"
    pf = f"{d}/profile.json"
    try:
        prof = json.load(open(pf))
    except Exception as e:
        print(f"FAIL [doctor] profile unreadable: {e}")
        sys.exit(1)
    try:
        json.load(open(f"{d}/settings.json"))
        say("PASS", "doctor", "settings.json parses")
    except Exception as e:
        say("WARN", "doctor", f"settings.json: {e}")
    desc = prof.get("description", "")
    L = desc.splitlines()
    name = prof.get("name", "?")
    say("PASS" if desc.strip() else "FAIL", "doctor",
        f"profile parses, name={name}, {len(L)} lines, {len(desc)} chars", pf)
    first = desc.strip().split(".")[0]
    say("PASS" if name.lower() in first.lower() else "FAIL", "purpose",
        "first sentence names the bot", ev(pf, [1]))
    oj = find(L, r"\b(one|only) job\b")
    say("PASS" if oj else "WARN", "purpose",
        "explicit 'one job' line" if oj else "no explicit 'one job'/'only job' phrase; job only implied by first sentence",
        ev(pf, oj or [1]))
    an = find(L, r"anti-jobs|\bnever\b|\bdon't\b|\bno (sends|trades|posts)")
    say("PASS" if len(an) >= 2 else "FAIL", "purpose",
        f"anti-jobs stated ({len(an)} lines)", ev(pf, an))
    if chief:
        if aid == chief:
            say("PASS", "rules", "chief-of-staff id check skipped (this is the chief-of-staff bot)")
        else:
            hit = find(L, re.escape(chief))
            say("PASS" if hit else "FAIL", "rules", "chief-of-staff id present", ev(pf, hit))
    else:
        say("MANUAL", "rules", "no --chief-id or CHIEF_OF_STAFF_ID set; skipped the chief-of-staff id check")
    for rule, pat in [
        ("approvals", r"approv|\bOK\b"),
        ("routing", r"routing|via SendToAgent|goes? (through|to) (the )?chief"),
        ("sign-in", r"sign-in|credential|2FA|QR"),
        ("failure", r"failure|max 2 tries|at most twice"),
        ("storage", r"storage|drive"),
        ("lean", r"\blean\b|token discipline|silent when nothing|nothing waiting = end"),
    ]:
        h = find(L, pat) or find(L, r"standing-rules")
        say("PASS" if h else "FAIL", "rules", f"{rule} rule present", ev(pf, h))
    fid = re.findall(
        r"folder\b[:\s]+(?:[A-Za-z][A-Za-z -]*/[A-Za-z][A-Za-z -]*?\s+)?([A-Za-z0-9_-]{25,})",
        desc,
    )
    say("PASS" if fid else "FAIL", "rules",
        "own Drive folder id: " + (fid[0] if fid else "missing (name only)"),
        ev(pf, find(L, r"drive")))
    sents = [s.strip().lower() for s in re.split(r"(?<=[.;])\s+", desc) if len(s.strip()) > 40]
    dup = {s for s in sents if sents.count(s) > 1}
    say("FAIL" if dup else "PASS", "rules",
        "duplicated sentences: " + ("; ".join(list(dup)[:3]) if dup else "none"))
    ids = sorted(set(re.findall(
        r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", desc)))
    for i in ids:
        ok = os.path.exists(f"{ROOT}/agents/{i}/profile.json")
        nm = json.load(open(f"{ROOT}/agents/{i}/profile.json")).get("name") if ok else None
        say("PASS" if ok else "FAIL", "rules",
            f"referenced bot {i} -> {nm or 'NOT FOUND (stale)'}", ev(pf, find(L, i)))
    one = find(L, r"one routine only")
    if one:
        say("MANUAL", "rules",
            "'one routine only' claim; compare to live routine list (see routines)", ev(pf, one))
    say("MANUAL", "rules",
        "contradictions need a read: check approval exceptions vs standing rules, and rule dates (older rules replaced?)")
      # Absolute posix paths with at least two segments, not URL paths.
    # A URL's host path is skipped because that slash sits after another slash.
    paths = sorted(set(
        p.rstrip(".,;:)'\"`")
        for p in re.findall(r"(?<![:/=\w])(/(?:[\w.<>-]+/)+[\w.<>-]+)", desc)
    ))
    for p in paths:
        ln = ev(pf, find(L, re.escape(p)))
        if "<" in p:
            say("WARN", "paths", f"templated path not checked: {p}", ln)
            continue
        if not os.path.exists(p):
            par = os.path.dirname(p)
            say("WARN" if os.path.isdir(par) else "FAIL", "paths",
                f"missing: {p}" + (" (parent exists; may be created on demand)" if os.path.isdir(par) else ""),
                ln)
            continue
        if p.endswith(".sh") and not os.access(p, os.X_OK):
            say("FAIL", "paths", f"not executable: {p}", ln)
            continue
        say("PASS", "paths",
            f"exists{' +x' if os.access(p, os.X_OK) and os.path.isfile(p) else ''}: {p}", ln)
    rel = sorted(set(re.findall(r"`(\./[\w.-]+)`", desc)))
    for r in rel:
        say("MANUAL", "paths",
            f"relative path {r}; resolve against the dir named next to it",
            ev(pf, find(L, re.escape(r))))
    sk = set(re.findall(r"(?:the |use the )?([a-z0-9]+(?:-[a-z0-9]+)+) skill", desc))
    sk |= set(re.findall(r"pstack[ /]([a-z-]+)", desc))
    lean = re.findall(r"Skills to lean on: ([^\n]+)", desc)
    if lean:
        sk |= set(re.findall(r"([a-z0-9]+[a-z0-9-]*) for ", lean[0]))
    for s in sorted(sk):
        ok = (
            os.path.exists(f"{ROOT}/workflows/{s}/SKILL.md")
            or s in PSTACK
            or os.path.isdir(f"{ROOT}/managed-skills/skills/{s}")
            or glob.glob(f"{ROOT}/plugins/cache/*/*/*/skills/{s}/SKILL.md")
        )
        say("PASS" if ok else "FAIL", "skills",
            f"skill {s} {'found' if ok else 'NOT FOUND'}", ev(pf, find(L, re.escape(s))))
    rn = sorted(set(re.findall(r"\b([a-z0-9]+(?:-[a-z0-9]+)+)\b(?=[^\n]{0,40}(?:routine|Mondays|wakes))", desc))
                | set(re.findall(r"plus ([a-z]+-[a-z-]+)", desc))
                | set(re.findall(r"\(([a-z]+-[a-z-]+), '", desc)))
    rn = [r for r in rn if r not in sk]
    say("MANUAL", "routines",
        "routines named in profile: " + (", ".join(rn) or "none"), ev(pf, find(L, r"routine")))
    au = os.listdir(f"{d}/automations") if os.path.isdir(f"{d}/automations") else []
    say("MANUAL", "routines",
        f"routine state is not on disk ({d}/automations has {len(au)} files); parent checks list, cron, paused, last run via its automation status")
    say("MANUAL", "drive",
        f"resolve folder {fid[0] if fid else '(none)'} with the Drive connector; expect a folder owned by the owner, named after the bot")
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M %Z")
    body = "\n".join(out)
    n = {k: sum(l.startswith(k) for l in out) for k in ["PASS", "FAIL", "WARN", "MANUAL"]}
    print(body)
    print(f"SUMMARY {name} {aid}: " + " ".join(f"{k}={v}" for k, v in n.items()))
    if args.out:
        outp = args.out
        parent = os.path.dirname(outp)
        if parent:
            os.makedirs(parent, exist_ok=True)
        open(outp, "w").write(
            f"# verify-bot: {name} ({aid})\n\nRun {stamp} by verify_bot.py, read-only.\n\n```\n{body}\n```\n\nSUMMARY "
            + " ".join(f"{k}={v}" for k, v in n.items()) + "\n"
        )
    sys.exit(1 if n["FAIL"] else 0)

if __name__ == "__main__":
    main()
