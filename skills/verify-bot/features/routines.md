# Routines
Routines named in the profile exist, run on a sane schedule, start paused when new, and last ran clean.
## Sub-features
- `rt-names` profile names vs live list.
- `rt-cron` least frequent useful schedule.
- `rt-paused` new routines paused until the owner OKs.
- `rt-lastrun` last run succeeded.
## How to get to it (user POV)
The owner sees a routine fire when expected and stay quiet otherwise.
## Driving it with verify_bot.py
Preconditions: doctor PASS.
- `verify_bot.py <id> | rg routines` lists names from the profile.
- Live state: parent's automation status, or the bot's ROUTINES line.
## Gotchas
Routine state is not on disk. Never resume a paused routine to test it.
