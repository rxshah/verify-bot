# Verify bot

<img src="assets/icon.png" width="128">

Verify bot is the skill a Grok Bot loads after it creates or tunes another bot. It proves the live profile, rules, paths, skills, Drive folder, and routines match the intended job. The check is read-only.

## Install

### As a plugin

1. Install this plugin from the repo's marketplace listing. The add link goes here once Cursor lists it.

### By hand

1. Copy `skills/verify-bot` into the agent's skills folder. Keep `verify_bot.py` and `features/` next to `SKILL.md`.

## What it does

Run `verify_bot.py <id>` first. It must print `PASS [doctor]` before any other check. The script flags purpose, standing rules, referenced bot ids, paths, and skills. You then resolve Drive and routine checks by hand, and you may send a one-line probe to the bot.

Set `AGENT_DATA` or pass `--root` if the default platform agent-data path is not right. Set `CHIEF_OF_STAFF_ID` or pass `--chief-id` to require that id in each profile. If you leave it unset, the chief-of-staff id check is skipped.

Write the report with `--out`. Never edit a profile, routine, Drive file, or another bot to make a check pass.


## Contributing

Changes go through pull requests and are reviewed automatically before merge.
## License

MIT. See LICENSE.
