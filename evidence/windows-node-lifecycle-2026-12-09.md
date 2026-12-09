# From installation to independent verification: Windows Node Runner 0.1.3
**December 9, 2026 | Physical engineering record | SickB Chain 5016**

Today the founder used the same Windows laptop for normal work and community node lifecycle testing. An existing V3 Ubuntu node was already on the machine. The objective was to make operating a SickB full node approachable through ordinary Windows entry points, rather than requiring a new operator to assemble the underlying services by hand.

## What was demonstrated
The public download at [SickB.io](https://sickb.io/nodes/windows) matched the reviewed 820,008-byte ZIP (SHA-256 `d6aff9da35f41685e9fd20626b5fca94442435104aed53bcce625750a186c453`, internal source `144a10374b8f59e76d1075609b2ebd5fa8b44e0b`). Version 0.1.3 is an unsigned, founder-directed early community release, not a security certification. Do not bypass operating system security protections. Version 0.1.0 remains withdrawn.

An [in-place migration](windows-node-migration-2026-12-09.md) preserved chain history. Running the same-version installer again opened the existing dashboard instead of creating a second node. Normal Windows restart triggered automatic node startup and reconstruction, eventually returning to verified status on the migrated installation. A subsequent physical sleep/wake resumed at block 381,562 and advanced to 381,663, with both safe hash and historical checkpoint matching. The separate V3 node returned to green after the expected host interruptions.

Full removal unregistered the community distro while leaving the separate Ubuntu distribution running. Three deliberately placed unowned test files survived with identical SHA-256 hashes. The installer subsequently refused to overwrite unowned legacy files. Those files were archived rather than deleted.

A fresh community installation on the same PC then completed with exit code 0. The dashboard independently reconstructed history and displayed synchronized, history-verified status. At the installed-state collector observation (21:24:20 UTC), local block 381,812 had both hash checks matching and verified persisted state.

## Measured evidence
Seven collector reports from two runs were retained privately; the following is a minimized transcription. The second run established a baseline before installation, rather than before WSL was originally installed.

| UTC, December 9 | Observation |
| --- | --- |
| 18:42:17 | Migrated node 381,562; both hash checks match; 534 installed packages exactly match their lock versions, six lock entries absent, none older |
| 19:19:35 | Restart observation at 381,562; both matches; collector counted one verified restart, but an earlier screenshot showed genesis reconstruction |
| 19:49:23 | After sleep/wake, 381,663 and both matches; collector classified this as healthy, not a verified sleep event |
| 20:18:29 | Community distro and sign-in task removed; existing Ubuntu registered; remaining files recorded |
| 20:30:21 | New pre-installation baseline: one distro, no community node files |
| 21:24:20 | Fresh install: all 540 dependency-lock entries match exactly; no older, absent or outside-lock packages |
| 21:36:30 | Restart: automatic reconstruction underway at 104,391; collector explicitly reported reset to genesis and failed saved-state recovery |

The clean installation comparison recorded ten explained new shortcuts, eighteen explained SickB file entries and one unclassified file. No added or changed Windows firewall rules, service entries, portproxy entries, execution policy or inbound listener entries were detected at installation within readable inventory. Community WSL reported zero mounted Windows drives and disabled Windows interoperability. The dashboard rejected tested foreign host/origin requests with HTTP 403. These are bounded observations, not a comprehensive security audit or guarantee that all other system state was unchanged.

## What the next release will improve
The test exposed two concrete lifecycle improvements: ordinary restart can trigger unnecessary reconstruction from genesis, and the first full uninstall reported success while leaving a pending-uninstall marker and pause marker. A second uninstall resolved the pending condition; the unowned-file guard then worked as designed. Both need precise regression coverage.

Other findings will be reviewed rather than guessed away: the migrated package set differs from the clean 540-package lock; container metadata could not be read by the collector; one existing Windows firewall rule changed after restart, alongside 24 added and 24 removed service records (total unchanged); one file remains unclassified. Each fresh installed/recovery 60-second network sample included one unattributed HTTPS-port observation. DNS-based attribution is limited, and the observed connection labels require review. No cause or security conclusion is asserted for those findings. Eight scripts are unsigned. Full host inventory was not readable without elevation.

The collector correctly instructed us to stop on the confirmed fresh-install reset. We preserved the evidence instead of running more destructive tests. The later verified outcome of that final reconstruction was not captured in the supplied reports. Keep-data removal, complete baseline-to-final-removal comparison, full restart/sleep suite, first-time WSL setup, independent outside operators and broader security review remain open.

## Road to community ownership
A person can now download the Windows package, install a separate community node, observe its reconstruction and compare its local chain history to sampled public references. That is real progress. This does not make the node a validator, prove parent-chain settlement or establish full decentralization.

The engineering objective is to keep the operator experience simple and improve recovery, ownership-aware cleanup, diagnostics and contextual guidance with the receipts from each release. The [lifecycle plan](../docs/node-runner-lifecycle-acceptance.md) remains the historical test plan; this record documents what actually happened.

**REBUILD. VERIFY. REPEAT.**
