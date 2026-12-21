# Movie Seat Watcher

A shareable [Hermes Agent](https://hermes-agent.nousresearch.com/docs) skill for finding movie showtimes and verifying adjacent seats through an **already connected official District MCP**.

**Checks only: no holds, bookings, payments, logins, or automatic background monitoring.**

## What it does

- Checks your selected movie, cinemas, dates, formats, budget, and seat preferences.
- Verifies exact seats from each show's own map rather than assuming availability from seat counts.
- Accounts for aisle gaps and actual seat positions when checking adjacency and centre alignment.
- Reports missing MCP capabilities and incomplete coverage honestly, without scraping websites.
- Supports optional finite monitoring only after you explicitly approve its schedule and delivery destination.

This is an instruction skill, not a standalone executable, an MCP server, or an official District/PVR product. Seat availability and prices can change before you book manually. Its real seat-checking behavior depends on your model and the data/tools District exposes.

## Requirements

1. Hermes Agent with skill support and a configured model.
2. Your own official District MCP connection, exposing read-only movie discovery and showtimes; exact-seat checks also need a read-only session seat map. Availability of these capabilities depends on your connection/region. If the map is unavailable, the skill reports an unknown seat match.
3. For optional monitoring only: a configured scheduler and delivery channel. Nothing is scheduled by installing the skill.

Use the Hermes connection/setup interface to connect your own District account if needed, separately from this read-only skill. This repository includes no credentials, MCP server URL, account configuration, or guarantees about District access. Never send tokens, passwords, or OTPs in a chat or GitHub issue.

## Install from GitHub

Install the skill from this repository:

```bash
hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher
```

Review the normal third-party security scan and confirmation. Do not use `--force` to overwrite a personalized skill with the same name; back it up or install into a separate agent you choose.

Optionally subscribe to the repo as a skill tap:

```bash
hermes skills tap add pradsdev/movie-seat-watcher
```

An installable skill lives at [`skills/movie-seat-watcher/SKILL.md`](skills/movie-seat-watcher/SKILL.md). Its referenced [Bengaluru example](skills/movie-seat-watcher/examples/bengaluru.md) is bundled with the skill, so it also works after installation. The repo layout can hold additional skills later.

## Use

Start a new Hermes conversation and send:

```text
/movie-seat-watcher
Check [movie, language] in [city], at [cinemas], for [local dates]
in [timezone]. We need [party size] adjacent seats, with [seat preferences].
Formats: [any or list]. Budget: [none or amount/currency per seat].
One-time check only. Do not schedule anything.
```

You can describe centre tolerances or row hints; row letters aren't portable across auditoriums. Leave out optional format/budget limits if you have none. Missing required preferences will be requested. The optional Bengaluru example is not selected automatically.

For monitoring, explicitly provide the cadence, timezone, start/end or finite duration, movie/date scope, and an already configured delivery destination. The agent must calculate and confirm run count/cost exposure and read back the scheduler's records before claiming activation. Monitoring can consume model and MCP credits on every run. Unchanged scheduled runs stay silent; one-time checks always return a result.

## Publish your own copy

To publish a separate copy under your own account, download the files into a new directory. With [GitHub CLI](https://cli.github.com/) installed and your own Git identity configured, run:

```bash
git init -b main
git add README.md LICENSE .gitignore skills scripts
git commit -m "Share reusable movie-seat-watcher skill"
```

Then publish:

```bash
gh auth login
gh auth setup-git
OWNER="$(gh api user --jq .login)"
gh repo view "$OWNER/movie-seat-watcher"  # Check for an existing repo first.
# Continue only if the repo does not exist (not if auth/network failed):
gh repo create "$OWNER/movie-seat-watcher" --public --source . --remote origin --push   --description "Read-only movie showtime and exact-seat checks for Hermes via District MCP"
gh repo view "$OWNER/movie-seat-watcher" --json url,visibility,defaultBranchRef
```

If the repo name already exists, stop and choose a different name rather than pushing into it. Do not paste a GitHub token into chat. Configure your preferred Git author identity locally before committing; never put credentials in Git configuration or tracked files.

### Share it

Send friends this repository URL and install command:

```text
https://github.com/pradsdev/movie-seat-watcher
hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher
```

They must connect their own District MCP and provide their own preferences. Your connections, saved seat rules, watches, and delivery destinations are not shared. Publishing a repo does not automatically list it on a marketplace.

## Validate and contribute

```bash
python3 scripts/validate.py
```

The dependency-free validator checks package metadata, required safeguards, relative Markdown references, expected file layout, and common private-data patterns. It is a static check, not an exhaustive secret scanner or a live MCP integration test. Before pushing, inspect the staged content and do not add private state, logs, seat-map snapshots tied to accounts, `.env` files, or credentials.

Source workflow: extracted from a personal movie-seat-watcher skill, generalized for reuse. No personal settings or saved watch state are included. Your existing installed skill is not modified by this repo.

Documentation: [Hermes skills, GitHub installs and taps](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills). MIT licensed; see [LICENSE](LICENSE).
