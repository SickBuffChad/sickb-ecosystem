# HERD SPECTRUM — Audiovisual engineering concept
December 9, 2026 | Experimental only; no production integration authorized.

## Recover existing implementation
Use the current SickB visual language, not a replacement HUD. Authorized website source: src/app/nodes/AmbientSpectrum.tsx (ambient animation gated by node/RPC state, not measured audio), SyncProgress.tsx and syncProgress.module.css (existing reconstruction artwork), NodeLab.tsx, HerdRadio.tsx (Spotify embed). Local My Node uses the existing Node Runner sampler/status contract. Read current revisions and record them before prototyping. Do not alter the production app, installer, telemetry, credentials or infrastructure.

## Separate clocks and truth domains
Audio adapter -> frequency analysis (FFT/log bands, smoothing, peaks) -> spectrum renderer.
Node adapter -> validated timestamped samples/events -> block stream + actual progress + health.
Media clock -> scene cues and replay scheduling. These may share a visual renderer but cannot manufacture chain events. Optional symbolic heartbeat line evolves into spectrum; not a measured heartbeat.

| Mode | EQ source | Block source |
| --- | --- | --- |
| LIVE | Authorized accessible audio; zero/muted state if inaccessible | Actual read-only node status |
| REPLAY | Local authorized recording or precomputed frequency envelope | Recorded real telemetry with original time and explicitly labeled time mapping |
| DEMO | Synthetic input or cleared local audio | Explicit simulated telemetry, not verification evidence |

No audio capture from or bypass of protected Spotify cross-origin iframe. Browser Web Audio analyzer can process permitted local/media source; local recording may be analyzed offline for video. Do not upload copyrighted audio, detailed derived soundtrack data, or private media to public Git. No music playback or rendering of copyrighted audio in public demos without rights.

## Visual design
1990s LED spectrum analyzer, varied SickB colors (green, amber, pink, cyan, violet), visible frequency bands and peak decay. Blocks enter from right and travel left when actual observations advance. Music controls appearance/intensity, never counter values. During catch-up, aggregate high-volume observed height differences with clear delta/rate and source label; don't invent each block's hash or pretend every height was independently observed. Timestamp source, stale age and state semantics; indicate disconnect, reset/reorg and gaps honestly. Keep actual head, safe coverage and checkpoint comparisons separate. No inferred transaction counts. Read-only status; no keys, wallets, signing, privileged services or inbound access required.

Suggested conceptual sample: elapsed_ms, source_label, local_height, sampled_reference_height, safe_coverage, historical_checkpoint_status, connection_state; optional public hash only if actually observed and appropriate for sharing. Schema is a proposal; recover real existing contract before code. Capture sanitized timestamps and observations, not private endpoints, account IDs or raw operational logs.

## Prototype acceptance
- Audio silent while node advances: EQ falls, real block stream continues.
- Node stale/disconnected while music plays: block stream stops, status changes, EQ continues.
- Large height delta: aggregate truthfully; no synthetic measured progress.
- Height reset/reorganization: explicit state, no phantom continuity.
- Same replay inputs and mapping yield deterministic frame timing; replay caption persists.
- Real FFT drives bands in permitted audio mode; synthetic mode visibly labeled.
- Renderer honors mute, reduced motion, readable contrast, no hazardous flashing; test accessibility.
- Production remains untouched; no shared secrets or private telemetry export; no auto-deploy.
- Video should feel continuous and cinematic, not static title cards. The main drop is a cue for the renderer's visual reveal, not a command to increment actual block numbers.

An earlier in-chat silent simulated concept demonstrated intended independence of EQ and block motion; it was not a verified running implementation. No production code, live audio analyzer or telemetry replay package exists in this branch yet. Next: recover actual assets/telemetry, establish offline test fixture with cleared data, build standalone prototype separately, then review before any integration.

## December 9 evidence handoff

The [replay fixture](replay/node-runner-observations.json) now supplies six historical sequences for the standalone prototype. Use the [clock rules and independent review cases](EVIDENCE-AND-REPLAY.md#fixture-and-playback) when connecting the renderer. The [independent review of Fable's implementation](HERD-SPECTRUM-REVIEW-95c9b68.md) records the five historical passes and the outstanding interactive defects.
