---
name: movie-seat-watcher
description: "Use when finding movie seats in India via District MCP."
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [movies, seats, district, monitoring]
    category: productivity
---

# Seat Scout (India)

Movie seat finder for Hermes + District. Public-facing name: Seat Scout; installation identifier: `movie-seat-watcher` (unchanged for compatibility).

**India only:** District currently operates in India. This skill covers cinemas in India available through District, not worldwide listings. City, cinema, and read-only seat-map coverage depend on the connected service.

## When to Use
Use for one-time movie showtime and exact-seat checks, or explicitly requested finite monitoring, through a connected official District MCP. This is an agent instruction skill, not a standalone app or booking service. The user books manually.

## Prerequisites and preferences
- For connection prerequisites and current provider restrictions, read [references/setup.md](references/setup.md) when setup is relevant. District's published OAuth callbacks do not currently list Hermes; do not assume a new direct sign-in is supported or bypass callback restrictions. This guide does not authorize setup, login, or background activity during a seat check.
- Require an already connected official District MCP with read-only discovery/showtime tools. Seat recommendations additionally require read-only seat-map access for each session. If tools or details are missing, report the limitation; do not invent an endpoint or switch to websites.
- Ask only for missing movie title/language, city or user-provided coordinates, cinema list, dates, party size, and seat preferences. If dates alone are absent, offer today plus the next two calendar dates in the user's local timezone. Confirm the timezone before computing dates. Never infer location from host timezone.
- Seat preferences may describe horizontal/vertical centre tolerance, adjacency, accessibility, format or row hints. Ask about optional maximum price and formats only when relevant. No city, venue, party size, row letters, price, or delivery destination is a personal default in this shared skill.
- Reuse preferences already explicitly supplied in the conversation or private saved settings. Save settings only with consent, in the active profile's private state area resolved from its runtime home. Never require a publisher's absolute path or include settings, watch state, or credentials in this repository.
- An optional venue example is in [examples/bengaluru.md](examples/bengaluru.md). Load it only if requested; it does not select venues for the user.

## Procedure
### 1. Enforce read-only scope
Use only District MCP `search` and read-only `execute` operations for movie, showtime, price, and seat-map data. Tool names may be namespaced by the runtime. Discover current schemas before calling tools; use returned operation names, IDs, and input fields rather than guessing them.

Never call `act` or `pay`, create seat holds, book, pay, cancel, or edit accounts. Never request or enter credentials/OTPs, start a login, evade access controls/CAPTCHA, or bypass rate limits. Do not search, extract, or browse District, BookMyShow, PVR, or other websites as a fallback. If District MCP is unavailable or lacks detail, mark that information unavailable and explain why.

### 2. Resolve title and cover the requested scope
Resolve the exact movie and language using District MCP search. If search is empty, use the read-only movies home feed (`consumer.discovery`) only when exposed by current MCP discovery, then match the exact title/language. An unresolved title is not proof that bookings have not opened.

Discover and call the current movie-showtimes operation (for example `consumer.movie_showtimes` if exposed). Use returned movie/venue/session IDs and the confirmed location. Filter by every requested date and cinema. Format labels and venue capabilities must come from current responses, not remembered listings.

Maintain a date-by-venue coverage matrix. For every cell record `checked`, `no show`, or `MCP error`, with limitations. A bulk response may cover multiple cells only when its scope and pagination prove coverage. Follow all pagination; do not leave cells unchecked without reporting them. Bound the workload: if there are too many sessions, ask to narrow the scope or clearly label unchecked sessions rather than claiming full coverage.

### 3. Verify each recommended session's seat map
Read each candidate session's own read-only map. Never infer seat availability or price across sessions or from show-level available-seat counts, tiers, or a provider's `best_seat` flag.

A qualifying party must have the requested number of contiguous physical seats, all with exact `available` status. Use the map's actual row/column positions, aisle gaps, and blocking information; consecutive seat labels alone do not prove adjacency. If the map cannot prove physical adjacency, label it unverified rather than recommending a verified pair/group.

For centre preferences, derive each row's horizontal midpoint from actual grid positions and gaps, compare the group's midpoint with the user's tolerance, and apply the vertical rule only when row layout/screen orientation support it. Mark physical centre approximate if uncertain. Row letters are hints, not universal auditorium positions. Honor accessibility restrictions and don't recommend restricted seats unless the user is eligible and requests them.

Match the session/tier price and currency to each exact seat. Report mixed prices individually, distinguish fees if disclosed, and do not claim an all-in total when fees are unknown. If any required detail is missing, report the match as unknown, not available. Availability is a snapshot; nothing is held.

Check every candidate session before saying `best`; otherwise say `best among checked sessions` and state the exact unchecked scope. Apply the user's venue/format order only after coverage is clear.

### 4. Optional visuals
Only create a visual if requested, using returned map fields. Do not invent missing seats/statuses or assume label order implies physical order. Derive centre markers from exact positions or omit them. Verify the rendered labels, statuses, and orientation against that session's map. Label it `MCP-derived diagram`, never a website screenshot.

### 5. Optional monitoring — explicit consent only
An ordinary one-time request never authorizes later checks. Do not create, activate, or continue a watch without an explicit user-provided schedule: cadence, timezone, and finite end time/duration. Never infer a schedule from release-day timing or use a default polling cadence.

Before activation, resolve scheduling capabilities and calculate the exact first/last firing times and finite run count using tools. Explain expected model/MCP usage, the per-run workload limit, watched movie/dates/venues/preferences, deduplication behavior, and delivery destination. Obtain consent to that exact schedule and delivery. Require an already configured scheduler and delivery channel; missing delivery or scheduling capability is a blocker, not permission to sign in or create accounts.

Store only necessary prior match fingerprints and progress privately, with consent. Each scheduled run uses bounded read-only District MCP calls. Alert only for newly listed eligible shows or material seat/price changes that newly meet criteria. Suppress duplicate alerts across linked jobs. Return `[SILENT]` only to a scheduled caller when unchanged or no match qualifies; report operational failures distinctly, without presenting missing data as no availability. Never use `[SILENT]` to suppress the result of a one-time user request.

Read back every created job and verify movie, venues, dates, timezone, first/last run, cadence, finite run count, delivery, and any linked deduplication state. Do not fire an immediate test unless explicitly requested. Stop at the endpoint or immediately on cancellation; verify job cancellation before reporting it. If the scheduler cannot guarantee a finite stop, do not activate it.

## Output
Keep results compact, grouped by local date, with at most one best matching option per requested venue/date unless asked for more. Include every checked venue, explicitly saying `No qualifying seats`, `No show found`, or `MCP error` as appropriate. Mention incomplete scope plainly.

Each match includes venue, local date/time and timezone, format/language, verified adjacent seat labels, availability, and per-seat price/currency. Use `seat match unknown` when exact availability cannot be verified. Include a check timestamp from a time tool and a District link only if returned by MCP. End with a short note that prices/availability can change and nothing was held or booked.

For a created watch, report the verified job IDs, movie, timezone, first/last check, cadence, finite run count, and delivery channel. Say whether an immediate test was explicitly requested and performed.

## Pitfalls
- A large available-seat count is not evidence that the desired seats are free.
- Adjacent numbers may straddle an aisle; row letters and centre rows vary by auditorium.
- Website snippets and remembered opening times cannot fill MCP gaps.
- A new user must supply their own preferences and connect District separately; installing this skill connects nothing and schedules nothing.
- Do not silently omit a venue, date, pagination page, or unchecked session when claiming complete or best results.

## Verification
Before responding, verify every requested date/venue cell has an explicit status; each reported group's exact session map proves availability and physical adjacency; each price belongs to that session/seat tier; centre claims are justified or labeled approximate; no website data was used; nothing was held or booked. Mark incomplete checks as incomplete.

For monitoring, verify explicit consent, exact finite schedule, read-back job records, private deduplication state, delivery destination, and cancellation/stop behavior. Never enable background activity during installation or a one-time check.
