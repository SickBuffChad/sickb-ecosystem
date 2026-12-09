# SickB Node 0.1.0: first community release and physical reconstruction

**Engineering record | December 7, 2026 (founder local date; release commits December 8 UTC) | Chain 5016**

**December 8, 2026 safety update:** Windows Node Runner 0.1.0 is experimental and is not recommended for new installations. Review found incomplete Windows drive isolation and unsafe removal of unrecorded files. If you already installed 0.1.0, do not run its uninstaller or rerun the installer; contact SickB engineering for version-specific guidance. Version 0.1.1 is a private test candidate cleared only for a disposable Windows lab. Native Windows acceptance is pending.

[Current status and review findings](node-runner-status-2026-12-08.md). The record below is historical; it does not recommend installing 0.1.0.

## Release and provenance

SickB published its first Windows community node installer on [Node Lab](https://sickb.io/nodes), with [installation instructions and download](https://sickb.io/nodes/windows). The founder removed the earlier community build and performed a fresh installation from the release workflow on his Windows laptop. The first physical 0.1.0 run reached the local dashboard's synchronized/history-verified state. This is founder-operated evidence, not an independent external acceptance test.

The release brings together the Linux node engine, dedicated Windows WSL2 installation (isolation defects subsequently identified), automatic signed-in startup, local My Node dashboard, recovery-state reporting, branded shortcut, ChadBot help and optional Herd Radio. The dashboard and reconstruction need no wallet, token purchase or operator credentials. ChadBot guide reading is wallet-free; optional conversations on SickB Social are public and require sign-in. No diagnostics or node telemetry are automatically attached to that handoff.

| Release identity | Value |
| --- | --- |
| Version | 0.1.0 |
| Package | SickB-Node-Windows-0.1.0.zip |
| Bytes | 437,017 |
| SHA-256 | `2915323f4b42fe163e5c621708d004190a39b2eb4587864eedbfd0b785d131b6` |
| Runner source revision (internal) | `862ed6b1dab8162ea15b53e26edcdcb29e53bf9b` |
| Runner merge revision (internal) | `113202036d6824133751c5a762a52b309d0c7030` |
| Website production release | `f19fd45c2157395a233edf1b91f792a5f37b61c0` |
| Public onboarding cleanup | `c26760e58d059c6d091bf1f1c553389daa5d1485` |
| Parent chain | Arbitrum One, 42161 |
| Public parent RPC | https://arb1.arbitrum.io/rpc |
| Public historical DA retrieval | https://das.sickb.io |
| Public SickB comparison RPC | https://rpc-mainnet.sickb.io |
| Nitro image digest | `sha256:0c0073bd312a2d14fbc6482056c07e9b66d4600ee2f01ab9f5e12e2190bb4317` |

The release team independently reconstructed the ZIP from pinned Git source and matched both the byte count and SHA-256 before website integration. The final runner CI reported seven green checks, including 206 Linux node tests and 181 Windows tests. One earlier startup test failed intermittently; six local reruns passed and all final checks passed on a new empty commit with unchanged package content. Automated Windows tests use a stand-in WSL executable and real shortcuts; they are not equivalent to physical hardware testing. The final website build passed. The package is unsigned; verify its official source and checksum, and do not disable Windows security or bypass organizational policy. Private source and CI artifacts are not attached here. A matching historical package hash identifies the bytes, not their safety.

## Physical installation

The operator's uninstall transcript reported exit code 0: keeper stop requested, sign-in task removed, only the community WSL distribution stopped and unregistered, its database deleted, shortcuts and Windows application files removed. The uninstaller reported that other WSL distributions were untouched. Preservation of the original V3 node's running health still needs a separate post-install measurement.

The fresh installation transcript records:

- Docker Engine 29.1.3, Python and networking prerequisites prepared inside the dedicated WSL environment.
- Linux x86_64, systemd and cgroup v2 resource checks passed; separate local ports were available.
- Published chain-configuration hash matched; Arbitrum One chain ID 42161 and historical log retrieval passed (154 ms in this run).
- Historical AnyTrust batch #1510: 5,412 bytes, tree hash verified against the parent-chain commitment (546 ms in this run).
- Dedicated non-login system account and verified public endpoint configuration; pinned Nitro image pull initiated.
- My Node opened with the installation-complete banner, a local status sample, ChadBot and Herd Radio. The operator then captured advancing reconstruction counters and the final green state.

This extends the earlier founder-operated Linux installation and reconstruction using public read endpoints. Public Linux distribution remains unavailable as of this release; no macOS or mobile node installer is claimed.

## Reconstruction observations

Values below are transcribed from the founder's screenshots in observed block order, not interpolated. Timing in shared messages is not a reliable stopwatch; no precise installation or synchronization duration is claimed.

| Local block | Sampled public latest head | Displayed progress | HUD state |
| ---: | ---: | ---: | --- |
| 10 | 378,605 | 0.00% | Starting |
| 11,054 | 378,612 | 2.92% | Reconstructing |
| 111,117 | 378,625 | 29.35% | Reconstruction, watching for advancement |
| 258,010 | 378,629 | 68.14% | Reconstructing |
| 378,625 | 378,638 | 100.00% | FOLLOWING; synchronized, history verified |

At block 111,117, the display reported the last advance 178 seconds earlier, despite recording prior measured progress. This block is immediately before the message-count boundary 111,118 documented in the [November recovery reconciliation](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md). The later samples establish that reconstruction continued beyond the pause and the historical recovery checkpoint. The screenshots do not establish the exact cause of that pause. The 68.14% sample reported +8,506 local blocks and +38 Nitro processed batches over 16 seconds; these are observed counters, not transaction throughput or a performance promise.

The final green HUD reports local safe coverage, matching sampled safe hash and matching historical checkpoint. The displayed 100.00% is rounded (378,625 / 378,638 is approximately 99.9966%); 13 live blocks remained relative to the sampled latest head. Published safe coverage and the live head are distinct. The final screenshot does not contain the raw hashes or exact safe comparison height. The historical checkpoint at block 306,978 is defined in the [December 3 reconstruction record](independent-mainnet-reconstruction-2026-12-03.md); the HUD reports its match, rather than furnishing a new independently captured raw RPC result. This does not establish Ethereum finality, a full range of independent hash comparisons or a third-party audit.

### Source integrity references

The following SHA-256 values identify the founder-supplied screenshot files as received for this record. The images themselves and the full raw logs are not included in this publication; these references allow later comparison to the same files, not independent authentication of their contents.

| Source screenshot | SHA-256 |
| --- | --- |
| Initial dashboard, local block 10 (`image(20261208-053833).webp`) | `da7143bb05c960a5d94bf7751981acc62fae780361fa4f4b93f677321459d50d` |
| Intermediate block 111,117 (`photo_2026-12-07_21-59-25.webp`) | `9156fe434f1fdbfd56fa616fd1e48d620544c3f84cd136d810ff4748fff05afd` |
| Final verified HUD (`photo_2026-12-07_22-04-59.webp`) | `5e9d84e7fb102b6729cfcfe906af84a1a752e24952aaa6e306108766c4b6af21` |

## Restart recovery: established issue, implemented change, open acceptance

The earlier physical Windows pilot reached FOLLOWING and both verification checks matched. After a Windows restart, the keeper and supervisor brought the node back without manual commands. Nitro detected missing head state, attempted repair, reset to genesis and reconstructed again. The same database storage was retained, but retaining the files did not prove a usable persisted execution state. That is the failure the 0.1.0 saved-state change addresses.

The final supervisor is designed to perform a controlled stop after FOLLOWING and sufficient runtime, look for Nitro's saved-state log, start again and confirm a loaded head without repair before recording a verified persisted checkpoint. It repeats as the chain advances under its configured conditions. A checkpoint not confirmed is not presented as verified. These mechanisms passed automated tests; **the first physical 0.1.0 saved-state confirmation and subsequent normal Windows restart are still pending**. No fixed recovery duration, universal rewind bound, abrupt power-loss resilience or pre-sign-in startup is claimed.

## What this changes and what it does not

The release originally offered a clean, credential-free reconstruction path using the package and public read services used by the founder. New installs are now discouraged. This gives external operators a practical path to reproduce the result, compare their local history and report discrepancies without trusting only a block explorer. The public DAS is a retrieval service for historical payloads, not an additional committee member. It remains an availability dependency, with parent-chain commitments constraining accepted data. The public reference comparison is a cross-check, not the source of local execution history.

The engineering evidence spans the November incident, [16 reconciled parent-chain recovery receipts](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md), December 3 genesis reconstruction, [December 6 V3 overnight recovery](node-lab-overnight-recovery-2026-12-06.md), and the December 7 public installer. It is now possible to build on dated, reproducible checkpoints instead of starting each experiment from an undocumented state.

Next evidence to collect:

1. Verified persisted-state checkpoint, normal Windows restart, retained state without genesis reset, both matching verification checks and original V3 health.
2. Controlled physical testing of the corrected 0.1.1 candidate before any new external installation invitation.
3. Wider operating-system, sleep, network failure, disk-full and power-loss tests; signed distribution and supported public Linux release evaluation.
4. Refresh ChadBot's stored reference material after publication; verify the public assistant against actual user questions without exposing diagnostics.
5. Investigate optional private-by-default participation, low-resource read-only monitoring and assertion verification. Full nodes, watchers, DA operators and active validators are separate roles. Any active validation or dispute participation requires a protocol configuration, permission and security review.

No rewards, decentralization of the sequencer or committee, active validator readiness, or independent third-party adoption is claimed. Corrections and reproducible observations are welcome.
