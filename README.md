# Movie Seat Watcher

Find movie showtimes and seats that match your preferences with [Hermes Agent](https://hermes-agent.nousresearch.com/docs) and District MCP.

Tell Hermes what you want to watch, where, and which seats you prefer. It checks the available shows and each show's seat map, then suggests matching seats. You book the tickets yourself.

## What you need

- Hermes Agent with a model configured.
- Your own official District MCP connection with access to showtimes and seat maps.

This is a skill for Hermes, not a standalone app. Installing it doesn't connect your District account or start monitoring.

## Install

```bash
hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher
```

Review the security scan and confirm the installation. If you already have a personalized skill with the same name, back it up before replacing it.

## Try it

Open a Hermes conversation and send a request like this:

```text
/movie-seat-watcher
Find 2 adjacent seats near the centre for Interstellar (English)
at PVR Vega City in Bengaluru tomorrow. Use Asia/Kolkata time.
Keep it under ₹800 per seat. Check once; don't book or schedule anything.
```

Swap in your movie, cinema, date, and budget. Hermes will ask if it needs more details. The title above is just an example, not a claim that a show is currently available.

You can choose other cinemas and describe your preferred rows or distance from the centre. There's also an optional [Bengaluru cinema list](skills/movie-seat-watcher/examples/bengaluru.md).

## How it checks seats

The skill uses District MCP only. It checks exact seat availability and physical adjacency, including aisle gaps, rather than relying on a show's available-seat count. If the connection can't provide enough detail, it says so instead of guessing or scraping websites.

Prices and availability can change. The skill never holds seats, books tickets, makes payments, or requests passwords or OTPs.

## Optional monitoring

To watch for new matching shows, explicitly give Hermes a check frequency, timezone, end time, and delivery destination. You'll also need a configured scheduler and notification channel. Hermes confirms the schedule before starting; checks may use model and MCP credits.

One-time checks always return a result. Scheduled checks alert only when a new show or seat/price change meets your criteria.

## Share

Send someone [this repo](https://github.com/pradsdev/movie-seat-watcher) and the install command above. They'll use their own District connection and preferences; your account details and saved watches aren't included.

MIT licensed. See [LICENSE](LICENSE). Not affiliated with District or PVR.
