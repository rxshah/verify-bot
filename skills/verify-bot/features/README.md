# verify-bot feature map
One file per check family. Baseline: bot id known, `verify_bot.py <id>` doctor lines PASS. Every proof cites profile.json:desc L<n>, a Drive metadata result, or a routine status line. A skipped check is reported as not verified, never as passed.

Each file has four H2s: Sub-features, How to get to it (user POV), Driving it with verify_bot.py, Gotchas.

- [Purpose](./purpose.md): one job, anti-jobs, behavioral probe.
- [Rules](./rules.md): standing rules, ids, duplicates, contradictions.
- [Paths and skills](./paths.md): scripts, files, skills exist.
- [Routines](./routines.md): names, cron, paused, last run.
- [Drive](./drive.md): own folder id resolves.
