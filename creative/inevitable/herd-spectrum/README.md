# Herd Spectrum prototype

Experimental. One self-contained page, no dependencies, no network use unless you enter an endpoint in LIVE. Nothing here is wired to the website, the Node Runner or any SickB service.

- **Play it:** open `herd-spectrum.html` in a browser and press Play.
- **Check it:** `node test-core.mjs` from this folder (Node 18 or later).

The design brief is [HERD-SPECTRUM.md](../HERD-SPECTRUM.md). The replay rules and review cases are in [EVIDENCE-AND-REPLAY.md](../EVIDENCE-AND-REPLAY.md).

## What drives what

| On screen | Driven by | Never driven by |
| --- | --- | --- |
| EQ, 24 bands by 16 cells, white peak caps | FFT of the audio that is playing: the built-in track or a local file you choose | Node data |
| Block lane, entering at the right and moving left | Node observations, on the node's own clock | Audio |
| Three Heartbeats | A cue sheet on the media clock. Symbolic. It measures nothing and says so on screen | Node data |

Bass energy changes glow and heartbeat height. It cannot change a counter, a status or a block position; `test-core.mjs` compares those with and without audio.

## Modes

| Mode | Telemetry | Label on screen |
| --- | --- | --- |
| LIVE | A read-only endpoint you type in: JSON-RPC `eth_blockNumber`, or a JSON document in this prototype's own sample shape (below). No endpoint is built in | `LIVE`, with the source host |
| REPLAY | The six sequences of the shared fixture, or a local file | `REPLAY`, with the speed (`1 s shown = N s recorded`), or `observed sequence · editorial timing` for sequences published without capture times |
| DEMO | A seeded script. Every height is invented | `DEMO`, a caption, and a watermark across the lane |

Audio in every mode: the built-in track "Herd Signal", which the page synthesizes from code and is original to this prototype, or a local audio file read in the browser. A local file is never uploaded. The page cannot read audio from Spotify or any embedded player, and does not try.

## What the lane shows, and what it refuses to show

- One observed step of +1 is one block. A larger difference between two observations is one amber block labeled with the difference, both heights and the time between them. It is never expanded into invented blocks.
- A lower height is a pink reset marker with both heights. Verification fields the new observation does not report go back to "not reported".
- A lost connection or a removed node is a dashed marker. Nothing enters until an observation says otherwise.
- The first observation, and a head loaded after a restart, are baselines. A repeated height, a tracker count, a timeout or any other row without a block height is a small tick in the strip above the blocks. None of these is drawn as work.
- Local head, reference head, safe coverage, safe hash, the 306,978 checkpoint and reported progress are separate fields. A field the source did not report reads "not reported".
- In REPLAY of the shared fixture the engine adds no state of its own. The status field shows only what follows from the published fields, and the record's own words are quoted on the line under the lane.
- While no new observation arrives the lane keeps scrolling, because time keeps passing. The head marker turns grey or pink and says why.

## Deterministic replay

In REPLAY and DEMO a frame is a pure function of the frame number (60 per second), the audio envelope, the observations, the speed and the cue sheet. "Verify replay" computes the whole timeline twice and prints a digest. Frame-step buttons and the arrow keys move one frame; "Save frame" writes a PNG. There is no video encoder in the page.

## Local files

- Audio: anything the browser can decode, up to 20 minutes.
- Telemetry: the fixture JSON (`format_version` 1), or one JSON object per line in this shape:

```json
{"schema":"herd-spectrum-sample/1","t":"2026-12-09T21:24:20Z","local":381812,"reference":381820,"safe":"covered","safeHash":"match","checkpoint":"match","parent":"ok","conn":"ok","note":"free text"}
```

Only the fields named above are read. `conn` may be `ok`, `disconnected` or `absent`; `safeHash` may also be `pending`.

## What was recovered and what was reused

From the existing website Node Lab (read under authorized access, nothing copied into this public branch): the ambient spectrum's 24 by 16 LED grid, its falling levels and its white peak line; the Node Lab colors for panels, cyan, pink, violet, amber and green; the rule that a status animation must not pose as an audio spectrum. From the Node Runner My Node page: the separation of head, safe coverage, safe hash and checkpoint, and the habit of showing a sample's age. No adapter for the Node Runner's local status page is in this public branch; the page reads only its own neutral sample shape. Herd Radio is a Spotify embed and has no audio this page may read, so nothing of it is used.

The Azo fonts are named first in the font list and are not bundled. Without them the page falls back to system fonts.

## Checks run, 2026-12-09

Implementation: the commit that adds this file on `experiment/herd-spectrum`. Input fixture: `../replay/node-runner-observations.json` as of `52dcce3`, embedded in the page and compared value for value by the test. Audio input class: synthesized in the page, plus a generated two-tone WAV for the local-file path. All 16 checks in `test-core.mjs` pass.

| Review case in EVIDENCE-AND-REPLAY.md | Mapping | Observed |
| --- | --- | --- |
| 1. December 6, silence then audio | 1x | Same three rows due at 0, 17 and 50 s in both runs. Parent connection changes at 17 s with no height change. One work cue, +1,031, at 50 s. Only the spectrum differs |
| 2. Audio over a gap | 60x, migrated lifecycle | EQ lit, lane empty, last observation 20 min old, next cue only at the next recorded row |
| 3. December 3 at 1x and compressed, seek back | 1x and 128x | Same row and same last event for the same source time. Seek back returns the same frame. Work cues are +111,117, +1 and +255,555 only. The reloaded 111,117 is a baseline. No event carries 306,978 or 306,979 and the checkpoint stays unreported |
| 4. Final Windows 0.1.0 and migration frames | order only | Gaps 13 and 80, progress `100.00` and `99.98` shown as rounded, reported matches shown. First migration row keeps safe hash "not yet verified". No time between rows is stated |
| 5. Fresh install to final restart sample | 15x | 381,812 with both matches, then a reset marker to 104,391 with matches cleared. No work cue. The record ends there |

Also run in headless Chrome on Linux: page loads with no console errors; all six tracks and a local JSONL file load; a local WAV lights the bands that hold its two tones; LIVE against a mock JSON-RPC on localhost shows a first observation and aggregated advances, and a dead endpoint shows "connection lost" while the EQ keeps running; the LIVE analyser path and the offline FFT give the same band heights within about one cell on the built-in track.

## Not done, not tested

- Nobody has listened to it. The audio was checked by its numbers only.
- Not opened by a person, and not run in Firefox, Safari or on Windows.
- LIVE was never pointed at a SickB node or the public RPC, and nothing here connects to a Node Runner. A recording in the sample shape is the way in for now.
- The "storyboard proposal" cue sheet uses the proposed times from STORYBOARD.md. They are not measured cues, and the master recording was not used.
- No video export. Frame-accurate capture needs an outside tool that steps frames.
- Reduced motion and contrast were set by design and by one screenshot, not audited. Crowded tick labels are dropped when all three label rows are taken; the line under the lane still shows the latest one.
