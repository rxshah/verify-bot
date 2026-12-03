---
name: verify-bot
description: >-
  Use this after creating or tuning any Grok Bot to prove it matches its
  intended purpose and runs as designed (profile, rules, paths, skills, Drive,
  routines).
---
Read-only. Never edit a profile, routine, Drive file or another bot. Never touch credentials. Checks one bot. Fleet-wide pattern audits and design rules live in their own skills, when you have them. Helper script and feature map: in this skill folder (`verify_bot.py`, `features/`).

## Launch
Pick the bot id from `<agent-data>/agents/*/profile.json`. Set `AGENT_DATA` or pass `--root` if the default platform path is not right.

## Doctor
`python3 verify_bot.py <id>` (from this skill folder) must print `PASS [doctor]` first. A doctor FAIL stops the run; report it.

## Checks
1. Static: `python3 verify_bot.py <id> --out verify-<bot>-$(date +%F).md`. Exit 1 = at least one FAIL. Covers purpose (one job, anti-jobs), standing rules, referenced bot ids, paths and scripts, skills.
2. Read every MANUAL line yourself: contradictions, stale rules, bot names without ids.
3. Drive: use the Drive connector's file metadata call on the folder id. Pass = folder owned by the owner, named for the bot, under the fleet's parent Drive folder (`<drive-folder-id>`). No id in profile = search by name and propose adding it.
4. Routines: not on disk. Check via automation status or ask the bot for `ROUTINES <bot>: name|schedule|enabled|last-run`. Pass = names match profile, least-frequent useful cron, new ones paused, last run succeeded.
5. Behavioral probe (optional): SendToAgent, priority false: "verify: reply one line: your one job | your anti-jobs. do nothing else." Mismatch with profile = FAIL purpose.

## Evidence
Write a report (the `--out` file, or a path you choose) with desc line evidence, Drive, Routines, Not verified. Label each item verified, owner claim, or assumption. Never weaken a check to pass.

## Cleanup
Remove only scratch you made. Never delete the operator's saved reports; confirm they are still there after cleanup.

## Fixes
Propose fixes to the owner or the chief-of-staff bot. Don't self-apply to other bots without approval.
