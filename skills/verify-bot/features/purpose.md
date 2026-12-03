# Purpose
The bot says what its one job is in the first sentence and what it never does.
## Sub-features
- `purpose-name` first sentence names the bot.
- `purpose-onejob` explicit "one job" or "only job" line (WARN if only implied).
- `purpose-anti` at least 2 anti-job lines.
- `purpose-probe` bot restates job and anti-jobs matching the profile.
## How to get to it (user POV)
The owner asks "what does this bot do?" and the profile answers in one line.
## Driving it with verify_bot.py
Preconditions: doctor PASS.
- Run `verify_bot.py <id> | rg purpose`. Expect PASS on name and anti-jobs.
- Probe: SendToAgent text in SKILL.md, step 5; compare reply to desc L1.
## Gotchas
Anti-job count is keyword based ("never", "don't"); read them. Probe is a message to the bot: send only when not mid-task.
