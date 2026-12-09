# SickB Node Lab: overnight recovery V3

**Engineering evidence report | December 6, 2026 | Chain 5016**

**Subsequent update:** [December 7 Windows community release](node-runner-community-release-2026-12-07.md) documents the public installer, later physical restart finding from the earlier community pilot and successful fresh 0.1.0 reconstruction. The V3 observations and limitations below are retained as of December 6. See the [December 8 Node Runner safety update](node-runner-status-2026-12-08.md) for current installation guidance.

## Result and provenance

Founder-operated laptop resumed after approximately eight hours with its lid closed. The operator reports opening the lid and observing recovery on a phone, without terminal commands or manual node restart. H#1 remained the permanent reference node. The following values are transcribed from founder-supplied My Herd screenshots; no raw supervisor logs, original screenshot files or independent RPC captures are included in this commit.

| Local time (CST, UTC−6) | Laptop status | Local block | Published blocks remaining | Parent |
| --- | --- | ---: | ---: | --- |
| Before opening lid (operator report) | Red, no heartbeat | Not sampled | Not sampled | Unknown |
| 12:18:10 | Connection unavailable | 374308 | 1031 | Lost |
| 12:18:27 | Catching up | 374308 | 1031 | OK |
| 12:19:00 | Published history verified | 375339 | 0 | OK |

The observed interval from the first captured unavailable state to verification was 50 seconds; from opening the lid the operator estimates one to two minutes. The reported published height advanced by 1,031 blocks; this is not a transaction or batch count. At the final sample the live reference was 375406, 67 blocks beyond the published head. No action was indicated. Laptop directory allocation was reported as 1.00 GiB before catch-up and 1.55 GiB afterward; H#1 reported 2.18 GiB at block 375339. These are point observations, not sizing or latency guarantees.

## Earlier experiments

- December 3: [genesis reconstruction](independent-mainnet-reconstruction-2026-12-03.md) on the founder's laptop through block 366673, with historical checkpoint match and later eth_syncing false; one controlled restart.
- December 5: separate founder-operated permanent node and laptop reported through the mobile My Herd pilot. At 18:07 the laptop reported 373190, 327 published blocks behind; at 19:14 both reported 373618, zero published blocks behind, historical checkpoint MATCH and 99.99% Verifying. The operator clarified a deliberate Wi-Fi interruption test was being initiated; do not attribute the earlier stall or catch-up to that deliberate outage without logs. At 19:16 the laptop reported stale heartbeat while H#1 remained at 373618. Subsequent outcome of that specific controlled Wi-Fi test is not independently archived here.
- December 6: overnight V3 recovery above. H#1 still used an older companion without a local-safe-head reading; its blue 99.99% status is a telemetry capability gap, not evidence that Nitro stopped.

## Verification boundary

The My Herd application reports health and synchronization, not cryptographic attestation of operator independence. Its newer companion requires fresh telemetry, parent/local RPC reachability, local safe coverage of the reference published height, matching hash there and historical checkpoint match before green published verification. The UI compares against a reference; it does not independently certify the newest parent-chain batch or Ethereum finality. TCP reachability alone does not establish historical DA retrieval. No claim of active validation, sequencer decentralization or third-party audit follows from this test.

V3 passes the observed user-facing lid-resume scenario. The exact running launcher/supervisor revision, persistent database identity, restart count, tunnel recovery sequence and local/parent raw RPC evidence still need recording. No clean external install or full Windows reboot pass is claimed. Both test machines were founder-operated, dependent on founder-provided parent RPC and AnyTrust access.

## Next gates

1. Preserve the exact successful local implementation and hashes privately before modifying it; capture sanitized evidence of resume, retained data and process state.
2. Test reboot, sleep, network outage across a new published batch, partial connectivity failure and recovery without manual commands, on the pilot laptop only.
3. Update the older H#1 companion in place after approved backup and compatibility check; do not restart healthy Nitro merely to update reporting.
4. Provide safe, read-only parent RPC and historical AnyTrust retrieval for a clean install without founder-only SSH credentials; protect production resources. Pin configuration and software; verify clean install and uninstall on isolated data paths.
5. External operator pilot, private by default; optional profile linking and badge only after meaningful evidence design.
6. Read-only validator configuration review; monitor assertions before considering authorized active validation, staking or dispute participation. Full nodes, watchtowers, active validators and DA operators are distinct roles.

Public documentation excludes internal access details, credentials, and operational scripts. Corrections and reproducible external observations are welcome.
