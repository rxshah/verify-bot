# Rules
Standing rules are present, current and consistent.
## Sub-features
- `rules-chief` chief-of-staff id present, when `--chief-id` or `CHIEF_OF_STAFF_ID` is set.
- `rules-six` approvals, routing, sign-in, failure, storage, lean present.
- `rules-ids` every referenced bot id exists (stale = FAIL).
- `rules-dup` no repeated sentences.
- `rules-contra` manual read for contradictions and superseded dated rules.
## How to get to it (user POV)
The owner adds a dated rule; the bot must follow it and drop the older one.
## Driving it with verify_bot.py
Preconditions: doctor PASS.
- `verify_bot.py <id> | rg '\[rules\]'`. FAIL lines name the missing rule.
## Gotchas
Keyword matches can pass a rule that is only mentioned in passing. Bot names without ids are not checked for staleness.
