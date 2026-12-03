# Paths and skills
Every script, file and skill the profile names exists and scripts are executable.
## Sub-features
- `paths-exist` absolute paths named in the profile exist.
- `paths-exec` .sh files are +x.
- `paths-relative` ./x paths flagged MANUAL.
- `skills-exist` named skills found in workflows/ or pstack.
## How to get to it (user POV)
The bot runs a command from its profile and it works.
## Driving it with verify_bot.py
Preconditions: doctor PASS.
- `verify_bot.py <id> | rg '\[(paths|skills)\]'`.
## Gotchas
Flag files created on demand (like outbox/PAUSE) show WARN, not FAIL. Existence is not a run test; do not run a bot's send scripts to test them.
