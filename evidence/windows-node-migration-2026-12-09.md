# Windows Node Runner: in-place recovery and migration evidence

**December 9, 2026 | Chain 5016 | One founder-operated Windows test**

**Result:** observed application migration 0.1.0 to 0.1.3, recovery from saved state, local advancement and sampled safe/history matches. This supersedes the pending physical migration statement only for this installation; the [December 8 safety notice](../docs/node-runner-status-2026-12-08.md) and withdrawal remain in force.

| Provenance | Value |
| --- | --- |
| Source revision (internal) | `144a10374b8f59e76d1075609b2ebd5fa8b44e0b` |
| Windows ZIP | 820,008 bytes |
| SHA-256 | `d6aff9da35f41685e9fd20626b5fca94442435104aed53bcce625750a186c453` |
| Independent AI review handoff (internal) | `51183e98640f7d670843233d3b45869f00d6e0bb` |
| Physical record revision (internal) | `ccfb6b7d8c6304049cb73517491923a6699fdbb7` |

The internal source/review identifiers are provenance, not a claim that the private files are publicly accessible. The reviewer reported 158 tests passed, 13 root-required skips, one known native failure tracked separately, and authorized this specific experiment without a checkpoint after two checkpoint methods failed. This is not an independent human audit.

## Observed runtime sequence

- The earlier 0.1.2 attempt reported a clean Nitro stop and passed dedicated WSL isolation checks; Ubuntu snapshot HTTP 500/502/503 errors prevented security maintenance. The updater held the node stopped and reported the database untouched.
- 0.1.3 recognized the interrupted transaction and the recorded clean shutdown. The snapshot index attempt ended after 600 seconds.
- The release lock covered all 532 installed packages before maintenance. The helper retrieved 115 packages (76 MB as reported) from archive.ubuntu.com and verified each size and SHA-256 against the release's snapshot-derived lock. APT reported 113 upgrades, two new packages, zero removals. Final comparison covered 534 installed packages at the locked versions or newer; security updates remained enabled.
- Docker and dedicated node-bridge isolation checks passed. The updater reported program and shortcut replacement, unchanged database folder and configuration, and exit code 0 with version 0.1.3 committed. The operator pause was preserved.
- The startup task had been manually disabled during the lab test. An ownership-checked resume procedure was supplied; the subsequent local dashboard demonstrated recovery. Exact task command output is not included.

## Local dashboard observations

| Field | Recovery sample | Following sample |
| --- | ---: | ---: |
| Local block | 380,497 | 381,279 |
| Sampled public latest | 381,350 | 381,359 |
| Difference | 853 | 80 |
| Progress toward sampled latest | 99.78% | 99.98% |
| Status | Recovering from saved state | Synchronized · history verified |
| Own safe coverage | Catching up | Covered |
| Safe block hash | Not yet verified | MATCH |
| Historical checkpoint 306,978 | MATCH | MATCH |

The final sample reported +782 local and +782 local safe blocks over 16 seconds, approximately 48.9 blocks/s for that observation only. The dashboard was green while 80 newer sampled blocks remained: green signifies verified published history and safe coverage, not exact live-head equality or parent-chain settlement. My Herd, which monitors the separate V3 installation, was reported green again; a temporary catch-up delay during maintenance was observed but its cause remains unknown.

## Evidence limits

These are transcribed fields from founder-provided console output and two local HUD screenshots, not an independently replayed RPC test. Original screenshots and raw logs remain in the founder's engineering conversation; no raw private logs or credentials are published. The Nitro image was unchanged. No verified checkpoint/restore, complete machine identity comparison, fresh install on another machine, post-update reboot/sleep test, native Linux migration or public signing acceptance is established. No general public rollout is authorized. The separate native quiesce defect, download timeout issue, progress visibility and prefetch-before-stop remain follow-up work.

[Founder journal](../founder-journal/2026-12-09-the-node-came-back.md)
