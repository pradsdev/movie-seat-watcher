# Seat Scout (India)

**Movie seat finder for Hermes + District.**

**Find the seats you'd actually choose.**

Two seats together. Near the centre. At your favourite cinema. Within budget.

A [Hermes Agent](https://hermes-agent.nousresearch.com/docs) skill that checks movie showtimes and each candidate show's seat map through District MCP, then returns a shortlist around your preferences. You choose the show and book it yourself.

**India only:** District currently operates in India. Seat Scout is for cinemas in India covered by District, not worldwide movie listings; individual city, cinema, and seat-map coverage depends on the connection.

![Movie Seat Watcher — movie seat checks with Hermes Agent and District MCP](assets/movie-seat-watcher.png)

[Get started](#get-started) · [Example request](#try-one-check) · [Setup guide](skills/movie-seat-watcher/references/setup.md) · [Troubleshooting](#troubleshooting)

## Get started

You'll need:

- **Hermes Agent**, configured with a model and tool access.
- **Your own working official District MCP connection**, with read-only movie discovery and showtimes. Exact-seat recommendations also need a read-only seat map for the selected session.
- A movie, city, cinemas, dates, party size, and seat preferences. Hermes asks for missing details; your personal settings aren't bundled here.

> **Check District access first.** District's published OAuth callback allowlist does not currently list Hermes, so a direct sign-in may be blocked. District also limits its connector to personal use/testing and currently disallows third-party apps built on it. This is an independent instruction skill, not a hosted service or provider approval. Read the [setup guide and official restrictions](skills/movie-seat-watcher/references/setup.md) before relying on a new connection.

### Install in Hermes

```bash
hermes skills install pradsdev/movie-seat-watcher/skills/movie-seat-watcher
```

Review the security scan and confirm. If you've customized a skill with the same name, back it up before replacing it. Installation connects no accounts, starts no monitoring, and books nothing.

Seat Scout is the public-facing name. The repository and installation identifier remain `movie-seat-watcher` so existing links, commands, and installations keep working.

### Alternative: Skills CLI

If you use the [open Skills CLI](https://github.com/vercel-labs/skills), it can discover and install this package too:

```bash
npx skills add pradsdev/movie-seat-watcher --skill movie-seat-watcher --agent hermes-agent
```

Requires Node.js/npm; follow the CLI's current prerequisites and interactive scope prompts. Choose one installation method, not both. For a profile-specific Hermes setup, prefer the native Hermes command above. The Skills CLI supports a Hermes target, but installing the instructions does not configure District, a scheduler, or notifications, and does not establish compatibility with other agents.

## Try one check

Ask Hermes:

```text
Use movie-seat-watcher.
Find 2 adjacent seats near the centre for Interstellar (English)
at PVR Vega City in Bengaluru tomorrow. Use Asia/Kolkata time.
Keep it under ₹800 per seat. Check once; don't book or schedule anything.
```

Replace the movie and cinema with ones you want to check. This is an example request, not a claim that the film is currently showing. An optional [Bengaluru cinema list](skills/movie-seat-watcher/examples/bengaluru.md) is included; it is never selected automatically.

### What you get

- A compact shortlist grouped by local date and cinema, with showtime, format/language, exact seat labels when verified, and per-seat prices.
- Checks against each recommended session's own map. Consecutive seat numbers alone don't prove adjacency across an aisle.
- Explicit `No qualifying seats`, `No show found`, or `MCP error` results rather than silently omitted cinemas.
- A check timestamp and clear limits on coverage, fees, and approximate centre alignment.

If a map can't verify the exact seats or adjacency, the answer says **seat match unknown**. A general “seats available” count isn't enough. Prices and availability can change; nothing is held or booked.

## Your idea of a good seat

Ask for seats together, a relative centre preference, a particular format, or a price ceiling. Row letters vary between auditoriums, so “near the horizontal centre” is more portable than assuming row J is always central. Accessibility requirements can be included too; restricted seats must not be recommended without eligibility.

The skill covers the dates and cinemas you request. If there are too many sessions to check, Hermes asks you to narrow the scope or identifies the unchecked sessions instead of claiming a complete search.

## Optional: watch for a new match

One-time checks always return a result. They never authorize later checks.

If you explicitly request monitoring, supply a cadence, timezone, finite end time or duration, and notification destination. Hermes confirms the exact schedule and expected model/MCP usage before starting. A working scheduler and delivery channel are additional requirements; the skill does not provision them.

Scheduled checks alert only when a new eligible show or a material seat/price change newly matches your criteria. Unchanged results stay quiet; operational failures are reported distinctly. Duplicate alerts are suppressed, and watches stop at the agreed endpoint or on cancellation. No default polling schedule is included.

## Safety and limits

- **Read-only District data:** uses discovery and read-only operations, not seat holds, bookings, payments, cancellations, or account edits.
- **No scraping or bypasses:** no fallback to cinema websites, CAPTCHA evasion, rate-limit bypasses, or invented availability.
- **No credentials in chat:** the skill never requests passwords or OTPs or starts a login. Connection setup belongs in your client's supported flow, outside a seat check.
- **Instructions, not a sandbox:** these rules guide the agent; they are not provider-side permission restrictions. Keep runtime approvals enabled and restrict tools where your client supports it.
- **Personal use, not a booking product:** coverage and read-only seat-map detail depend on District. This project is not affiliated with or endorsed by District or PVR.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Skill installed, but no District tools | Installation adds instructions only. Follow the [setup guide](skills/movie-seat-watcher/references/setup.md) and verify connection/tool discovery separately. |
| Sign-in fails or callback is rejected | Check District's current allowed callbacks. Hermes is not currently listed; ask District about supported access rather than retrying or bypassing it. |
| Showtimes work, exact seats don't | Your connection must expose a read-only map for that exact session. Without it, seat matching stays unknown. |
| No matching film or cinema | Confirm title, language, city, date, and venue. An unresolved title isn't evidence that bookings haven't opened. |
| No alerts arrive | A one-time check creates no watch. Explicit monitoring also needs a confirmed finite schedule and configured delivery. |

## Questions and sharing

[Open an issue](https://github.com/pradsdev/movie-seat-watcher/issues) with your Hermes version, the request you tried, and a redacted error. Don't include credentials, OTPs, phone numbers, booking details, or private seat-watch state. For District access or service policy, use the contact options in its [official documentation](https://github.com/Eternal-District/mcp-server-manifest).

Share this repository with someone planning their next movie night. They'll bring their own connection and preferences.

[Read the skill](skills/movie-seat-watcher/SKILL.md) · [District MCP](https://studio.district.in/mcp) · [MIT license](LICENSE)
