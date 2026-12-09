# Node Runner: current status and safety notice

**December 8, 2026 | Experimental Windows software | SickB Chain 5016**

**December 8, 2026 safety update:** Windows Node Runner 0.1.0 is experimental and is not recommended for new installations. Review found incomplete Windows drive isolation and unsafe removal of unrecorded files. If you already installed 0.1.0, do not run its uninstaller or rerun the installer; contact SickB engineering for version-specific guidance. Version 0.1.1 is a private test candidate cleared only for a disposable Windows lab. Native Windows acceptance is pending.

**Current December 9 update:** Windows 0.1.3 is available as a founder-directed early community release at [SickB.io](https://sickb.io/nodes/windows). [Physical lifecycle results](../evidence/windows-node-lifecycle-2026-12-09.md) now include verified public download, migration, fresh installation and chain reconstruction, automatic startup, observed sleep recovery and ownership-aware removal. Restart saved-state reliability and first-pass uninstall completion need improvement; security attribution and full acceptance remain open. This is not a general safety certification. 0.1.0 remains withdrawn. The December 8 record below is historical.

## What was demonstrated

The founder's [December 7 installation](node-runner-community-release-2026-12-07.md) reconstructed SickB Chain from genesis and displayed synchronized, history-verified status. That observation remains valid. It was not a comprehensive installer safety or recovery test.

## What the subsequent review found

Review of 0.1.0 identified Windows host drive access from the WSL environment and an uninstall ownership defect that could remove unrelated files. These are software defects, not findings of malicious behavior. Affected installations require individual guidance; do not use the old uninstaller. The previous invitation for community installations is withdrawn.

## Corrected development candidate: December 8 historical record

Version 0.1.1 is not a public replacement release. Founder-directed AI-assisted implementation and a separate AI review workflow corrected identified source-level defects and tested failure paths. Code reports 337 Python tests and 49 subtests passing. The latest reviewer reports 33 focused tests passing and has authorized this exact candidate for controlled disposable Windows testing only. Earlier applicable portable PowerShell tests and simulated collector lifecycle are not native Windows acceptance.

| Candidate identity | Value |
| --- | --- |
| Internal source revision | `64974f87170c03c4e6f64e662029665eaf83e94a` |
| Unsigned Windows ZIP size | 638,064 bytes |
| ZIP SHA-256 | `f3025ed2d02107410777fc77a8bd7328e797458bd62f9fb67a9fe35e028e2a49` |
| Internal review revision | `88587d7fd7423090d5d7586851521ce6a5cea7f7` |

Changes include ownership-aware removal, host isolation, current-run shutdown checks, privacy-aware diagnostics, a modeled 540-package Ubuntu inventory and mandatory signed package maintenance before node services start. The source-level findings are distinct from actual Windows runtime results. Public signing, source publication and licensing, native installation/recovery/uninstall tests and outside operator acceptance remain open. No independent human security audit or general installation recommendation is claimed. The source and full review records are private at this date; the identifiers above are provenance, not independently accessible proof.

At the time of the December 8 notice, the next step was practical Windows installation and recovery testing on disposable equipment. Existing chain operations and earlier reconstruction records are separate from this installer review.

## December 9: Windows 0.1.3 identity and next acceptance work

| Candidate identity | Value |
| --- | --- |
| Internal source revision | `144a10374b8f59e76d1075609b2ebd5fa8b44e0b` |
| Unsigned Windows ZIP size | 820,008 bytes |
| ZIP SHA-256 | `d6aff9da35f41685e9fd20626b5fca94442435104aed53bcce625750a186c453` |
| Internal review handoff | `51183e98640f7d670843233d3b45869f00d6e0bb` |
| Physical migration record | [December 9 engineering evidence](../evidence/windows-node-migration-2026-12-09.md) |

The founder-directed migration was performed on the founder's everyday Windows computer, not a disposable VM. The specific experimental migration was authorized by the separate AI review without a verified checkpoint. The successful observed migration is not blanket authorization for destructive tests on that computer or for other operators. The founder subsequently directed distribution of 0.1.3 as an early community release; the website update is separate from engineering acceptance. Website PR #971 merged and the founder subsequently verified the live download against the exact ZIP size and SHA-256. 0.1.0 remains withdrawn. Do not bypass OS security warnings. No general safety guarantee or human audit is implied.

The [physical lifecycle acceptance plan](node-runner-lifecycle-acceptance.md) identifies the remaining evidence needed for fresh installation, restart and ownership-scoped removal. It is a historical plan, not a record of tests already passed. See the [December 9 physical results](../evidence/windows-node-lifecycle-2026-12-09.md) for observed outcomes and remaining work.
