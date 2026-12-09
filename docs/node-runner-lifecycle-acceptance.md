# Windows Node Runner: practical lifecycle acceptance

**December 9, 2026 | 0.1.3 | Acceptance plan, not completed test results**

The purpose is to establish a maintainable community node lifecycle with evidence, without treating every future improvement as a blocker. This plan reuses the already reviewed package and existing redacted security evidence collector. See the [observed in-place migration](../evidence/windows-node-migration-2026-12-09.md) and [candidate identity](node-runner-status-2026-12-08.md#december-9-windows-013-identity-and-next-acceptance-work).

## Existing evidence (do not repeat)

- Earlier Windows fresh reconstruction and matching history, on the earlier 0.1.0 build.
- Exact 0.1.3 package review and successful interrupted in-place application update.
- Signed-snapshot-derived exact-package fallback, isolated environment checks and saved database recovery to matching published history on the founder's everyday Windows PC.
- The separate V3 node returned to green; temporary catch-up delay during maintenance was observed. Its cause remains unestablished.
- No Nitro image migration, verified checkpoint/restore or independent human audit was demonstrated.

## Next physical lifecycle observations

Use the exact 0.1.3 package. Record the operator, date, build hash, test outcome, and observed exceptions. A failed or incomplete operation is a result, not grounds to force cleanup. Before any destructive operation on an everyday machine, protect valuable personal/work/wallet data and unrelated WSL environments using appropriate existing backups. A spare machine or isolated VM is preferable; do not purchase hardware just to satisfy this plan. The only intentionally disposable data is the community-node database. Risk to unrelated data is not zero.

| Step | Required observation | What it establishes |
| --- | --- | --- |
| Website delivery | Official download returns 820,008 bytes and expected SHA-256 | Exact package delivered; not publisher authenticity |
| Existing installation | Run the 0.1.3 install entry point on the installed 0.1.3 node; opens My Node, no second distro/task/database or unexpected node stop | Normal duplicate-install behavior |
| Before removal | Record live node identity, redacted inventory, both MATCH rows, and V3 status. Prepare harmless unowned test files and record their hashes; avoid actual user data as test material | Before/after comparison for ownership protection; current installed snapshot is not the original pre-install baseline |
| Restart | Normal Windows restart and sign-in; My Node returns without CLI or manual repair, loads saved state and advances to both MATCH rows | One physical startup/recovery observation; deliberately interrupts both WSL nodes, so use a suitable maintenance window |
| Keep-data uninstall | Choice 1 stops and removes the owned node program, shortcuts, task and its runtime/network resources; dedicated distro/database remains; unrelated files and V3 identity retained | Preservation and cleanup branch, not a proof that a new installer can reuse the kept database |
| Full uninstall | Choice 2 with explicit confirmation, using the same extracted 0.1.3 package; only the owned distro/database and recorded files removed, no owned task/shortcuts or node firewall residue; harmless unowned files still match, unrelated WSL remains | Destructive cleanup ownership boundary on this environment |
| Clean baseline | After full uninstall, collect fresh baseline before running new installer | Baseline for a subsequent full install/removal comparison, not a retroactive pre-0.1.0 snapshot |
| Fresh install | Downloaded package, ordinary user entry point, no old installation records required; isolated node created, chain reconstructs, both MATCH rows and correct chain ID | First physical fresh 0.1.3 installation on this already-WSL-enabled machine; no proof of WSL bootstrap on a pristine PC |
| Recovery and cleanup comparison | Capture collector observations after install and recovery. If a full clean-baseline-to-uninstall proof is wanted, a later second removal supplies the final comparison | Stronger ownership and reproducibility record; do not call it complete before observations exist |

One normal restart is a useful first release observation. The full existing security acceptance protocol specifies three restarts and one sleep/wake; retain that distinction. Record the Ubuntu repository branch actually exercised; a second fallback success does not establish the normal snapshot route.

## Evidence handling

Use the extracted package's **Check SickB Security.cmd** (the existing collector). It produces typed, redacted evidence in the user's local evidence directory. Retain only reviewed `evidence-*.json` exports for sharing; never share the local-run or local-baseline files, raw configuration, raw logs or credentials. The collector does not grade a test PASS. It can report NOT_MET, NOT_TESTED or INCOMPLETE; missing baseline and stopped-node limitations must remain visible.

Screenshots of the dashboard, exact exit codes, measured advancement, package hashes, and a short description of any manual intervention complement the collector. Evidence on one machine supports the stated observation only. A second operator or clean Windows environment adds coverage without requiring a different developer to rewrite the software.

## Release assurance and follow-up

A founder may choose an early, explicitly unsigned community distribution after evaluating the evidence and communicating residual risks. No claim of general-purpose safety, independent audit, code signing or universal compatibility follows from that decision. Keep known severe ownership or isolation defects release-blocking. Keep nonblocking reliability and usability findings in the backlog with the exact affected build and a practical correction plan.

The current outstanding items include W013-01 (slow package download can overrun its deadline), visible maintenance progress, prefetch before stopping a node, native Linux quiesce/recovery, external operator acceptance, pristine-Windows setup, and publisher authentication. A corrected executable changes the package identity and needs a targeted delta review and appropriate physical regression test.

Code signing, public source availability, reproducible builds and human review are distinct assurance mechanisms. Public source disclosure is a separate founder and licensing decision; no change to proprietary source availability is made by this plan. Until a publisher-authenticated distribution is available, clearly label the package unsigned, pin the public checksum and preserve dated release provenance. A matching hash alone does not establish publisher identity or software safety.

No future test is reported as passed in this plan.
