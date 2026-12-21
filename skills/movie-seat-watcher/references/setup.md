# Set up Seat Scout (India)

This guide is for a personal Hermes installation. Installing the skill adds instructions, not a District account, integration server, scheduler, or notification service.

**India only:** District currently operates in India. Use this skill for cinemas in India covered by District; availability of individual cities, cinemas, and read-only seat maps varies. The installation identifier remains `movie-seat-watcher` even though the public-facing name is Seat Scout.

## 1. Check supported District access

Start with the official sources:

- [District MCP overview](https://studio.district.in/mcp)
- [District server manifest, installation guide, and restrictions](https://github.com/Eternal-District/mcp-server-manifest)
- [Hermes MCP documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp)

District currently publishes this Streamable HTTP endpoint:

```text
https://mcp-server.district.in/v2/mcp
```

**An endpoint is not proof of sign-in compatibility.** As checked on 2026-12-21, District's published OAuth redirect allowlist names callbacks for selected clients but does not list Hermes. A direct Hermes OAuth sign-in may therefore be blocked until District supports its callback. Check the current manifest before attempting authorization; don't substitute another app's callback, copy tokens between clients, or build a relay to bypass the restriction.

District documents guest discovery, but that does not guarantee guest access to every operation or read-only session seat map. If your supported connection cannot expose the required data, stop and report the limitation.

District also describes the connector as personal-use/testing only and currently disallows third-party apps built on it. Publishing these instructions does not grant permission to operate a hosted booking service, commercial integration, or shared District proxy. Consult District through the official documentation's contact options about access and intended use.

## 2. Connect outside a seat-check request

If District access is supported for your setup, use Hermes' supported MCP connection interface and the official endpoint. Follow the current Hermes documentation for authorization; don't put passwords, OTPs, callback codes, or tokens in a prompt, repository, or plaintext config example.

For a direct native MCP connection, this read-only command lists configured servers:

```bash
hermes mcp list
```

A configured server is not necessarily connected. Verify connection status and tool discovery in your Hermes client as well. A hosted connector may be managed separately from this CLI list; check it in the surface that owns that connection. Don't replace an already working connection simply because it was configured differently.

If authorization is blocked by District's callback allowlist, stop and contact District. This package does not include a universal one-command sign-in workaround. Never send credentials or OTPs to the assistant to fix setup.

## 3. Confirm read-only capabilities

Before requesting a recommendation, check that the connection exposes:

- `search` for current operation discovery.
- `execute` for read-only movie/title resolution and showtimes at your requested location.
- A read-only session seat-map operation with exact seat statuses and enough layout information to verify physical adjacency.

Tool names can be namespaced. Operation names and schemas must come from current discovery, not copied guesses. A show-level seat count or a seat-holding operation is not a substitute for a read-only map.

This skill never uses `act`, `pay`, login/OTP tools, or website scraping. An instruction skill is not an access-control boundary: keep runtime approvals enabled, and restrict the connection to read-only tools where your client supports filtering.

After installation, a bounded first request could be:

```text
Use movie-seat-watcher to check Interstellar (English) at PVR Vega City
in Bengaluru tomorrow, Asia/Kolkata. Find 2 adjacent seats near the centre,
under ₹800 per seat. Use read-only District tools only. If exact seat maps
aren't available, say so. Check once; don't book or schedule anything.
```

This is an example request, not a live listing. Replace the movie and cinema as needed. A successful package install does not verify District access or live seat availability.

## 4. Monitoring is a separate opt-in

Start with a one-time check. If you later want monitoring, provide cadence, timezone, a finite endpoint, and a destination supported by your configured delivery channel. Hermes must confirm the exact schedule, workload, usage expectations, and stop behavior before activation.

Installing this skill or completing this guide never authorizes a background job. Keep preferences, deduplication state, notification destinations, and credentials private in your own active runtime profile; never commit them to the shared repository.
