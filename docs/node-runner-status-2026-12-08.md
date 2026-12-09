# Node Runner: current status and safety notice

**December 8, 2026 | Experimental Windows software | SickB Chain 5016**

**December 8, 2026 safety update:** Windows Node Runner 0.1.0 is experimental and is not recommended for new installations. Review found incomplete Windows drive isolation and unsafe removal of unrecorded files. If you already installed 0.1.0, do not run its uninstaller or rerun the installer; contact SickB engineering for version-specific guidance. Version 0.1.1 is a private test candidate cleared only for a disposable Windows lab. Native Windows acceptance is pending.

**December 9 follow-up:** [One physical Windows 0.1.3 migration and saved-state recovery succeeded](../evidence/windows-node-migration-2026-12-09.md). This is a later observation, not a public release approval; the withdrawal and limitations below remain in effect. The December 8 record is preserved for provenance.

## What was demonstrated

The founder's [December 7 installation](node-runner-community-release-2026-12-07.md) reconstructed SickB Chain from genesis and displayed synchronized, history-verified status. That observation remains valid. It was not a comprehensive installer safety or recovery test.

## What the subsequent review found

Review of 0.1.0 identified Windows host drive access from the WSL environment and an uninstall ownership defect that could remove unrelated files. These are software defects, not findings of malicious behavior. Affected installations require individual guidance; do not use the old uninstaller. The previous invitation for community installations is withdrawn.

## Corrected development candidate

Version 0.1.1 is not a public replacement release. Founder-directed AI-assisted implementation and a separate AI review workflow corrected identified source-level defects and tested failure paths. Code reports 337 Python tests and 49 subtests passing. The latest reviewer reports 33 focused tests passing and has authorized this exact candidate for controlled disposable Windows testing only. Earlier applicable portable PowerShell tests and simulated collector lifecycle are not native Windows acceptance.

| Candidate identity | Value |
| --- | --- |
| Internal source revision | `64974f87170c03c4e6f64e662029665eaf83e94a` |
| Unsigned Windows ZIP size | 638,064 bytes |
| ZIP SHA-256 | `f3025ed2d02107410777fc77a8bd7328e797458bd62f9fb67a9fe35e028e2a49` |
| Internal review revision | `88587d7fd7423090d5d7586851521ce6a5cea7f7` |

Changes include ownership-aware removal, host isolation, current-run shutdown checks, privacy-aware diagnostics, a modeled 540-package Ubuntu inventory and mandatory signed package maintenance before node services start. The source-level findings are distinct from actual Windows runtime results. Public signing, source publication and licensing, native installation/recovery/uninstall tests and outside operator acceptance remain open. No independent human security audit or general installation recommendation is claimed. The source and full review records are private at this date; the identifiers above are provenance, not independently accessible proof.

The next step is practical Windows installation and recovery testing on disposable equipment. Existing chain operations and earlier reconstruction records are separate from this installer review. No new community participation is requested at this stage.
