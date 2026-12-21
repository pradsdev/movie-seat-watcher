# Movie Seat Watcher

![Find the perfect movie seats with Hermes Agent and District MCP](assets/movie-seat-watcher.png)

### Find the seats you'd actually choose.

Two seats together. Near the centre. At your favourite cinema. Within budget.

Movie Seat Watcher brings those preferences into one conversation with [Hermes Agent](https://hermes-agent.nousresearch.com/docs). Tell it what you want to watch, and it checks District showtimes and seat maps for a match. You choose the show and book the tickets yourself.

**Less seat-map hopping. A shortlist built around you.**

---

## Your idea of a good seat

Maybe you're particular about the centre rows. Maybe IMAX matters more than the cinema. Maybe you just want everyone sitting together without blowing the budget.

Give Hermes your movie, cinemas, dates, party size, and seat preferences. Add a format or price limit if you have one. The skill is designed to check each candidate show's own seat map, including aisle gaps, so consecutive seat numbers aren't mistaken for seats together.

## Ask like you'd ask a friend

```text
/movie-seat-watcher
Find 2 adjacent seats near the centre for Interstellar (English)
at PVR Vega City in Bengaluru tomorrow. Use Asia/Kolkata time.
Keep it under ₹800 per seat. Check once; don't book or schedule anything.
```

Swap in your own movie and cinema. Hermes asks for anything else it needs. For a starting point, there's an optional [Bengaluru cinema list](skills/movie-seat-watcher/examples/bengaluru.md).

### What comes back

> **Illustrative output only.** The show, seats, time, and price below are fictional, not a live availability check.

```text
Interstellar · English
Tomorrow · Asia/Kolkata

PVR Vega City, Bengaluru
• 7:30 PM IST · 2D
• J14 + J15 — adjacent and available in this example
• Near the centre; physical alignment approximate
• ₹650 per seat, before any additional fees

These seats match your request for two together under ₹800 each.
Prices and availability can change. Nothing was held or booked.
```

A live result includes the check time. If the seat map can't confirm a match, Hermes says so rather than turning a general “seats available” count into a recommendation.

## Catch a new show without checking all day

Looking out for a new listing or a better match? You can explicitly ask Hermes to monitor for a limited period and alert you when a new show or a seat/price change meets your criteria.

You choose the check frequency, timezone, end time, and notification destination. Hermes confirms the schedule before starting. Monitoring needs a configured scheduler and notification channel, and each check may use model and MCP credits.

One-time checks always return a result. Scheduled checks stay quiet when nothing newly qualifies. Installing the skill starts neither a watch nor a booking.

## Add it to Hermes

You'll need Hermes Agent with a configured model and your own official District MCP connection. Exact-seat recommendations require access to session seat maps.

```bash
hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher
```

Review the security scan and confirm. If you've already customized a skill with the same name, back it up before replacing it. Your connection and preferences stay yours; they aren't included in this repo.

## You stay in charge

The skill uses District MCP only, without website scraping. If the connection can't provide a detail, it reports the gap. It never holds seats, books tickets, makes payments, or asks for passwords or OTPs.

Prices and availability are snapshots, not reservations. This is a Hermes skill, not a standalone app or an official District/PVR product.

[Share the repo](https://github.com/pradsdev/movie-seat-watcher) with your next movie-night planner. They'll bring their own District connection and preferences.

MIT licensed · [LICENSE](LICENSE)
