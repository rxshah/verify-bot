# Drive
The bot's storage folder exists and belongs to the owner.
## Sub-features
- `drive-id` profile states the folder id.
- `drive-resolve` id resolves to a folder named after the bot, owned by the owner, under the fleet's parent Drive folder.
## How to get to it (user POV)
The owner opens the fleet Drive folder and finds the bot's logs.
## Driving it with verify_bot.py
Preconditions: doctor PASS.
- `verify_bot.py <id> | rg 'Drive folder'` gives the id.
- Drive connector file-metadata call on that id.
## Gotchas
Name-only folders can match duplicates; search may return several. Read only, no create or move.
