# Independent developer review

**Review path established December 2, 2026.** This is the recommended starting point for an outside engineer examining SickB's public documentation. It is not a security-audit report and does not assert that the checks below have been independently completed.

SickB Digital LLC's current official engineering reference is this repository. Deployed code, RPC responses, Ethereum contract state and dated transaction receipts take precedence over undated descriptions. The public portfolio contains selected evidence, not the private production source tree.

## First 30 minutes

| Step | Read or verify | What a reviewer should expect to learn |
| --- | --- | --- |
| 1. Network identity | [Developer start](developer-start.md#network-configuration) | SickB Chain 5016 (hex `0x1398`), an Arbitrum Orbit AnyTrust L3 parented to Arbitrum One 42161 |
| 2. Independent read-only RPC | [Chain-ID and block examples](developer-start.md#minimal-read-only-verification) | Record `eth_chainId` and block 10's hash from the public RPC, and report any mismatch or unavailable method |
| 3. Founding onchain record | [Genesis dedication evidence](../evidence/genesis-block-10.md) | Compare chain 5016, block 10, receipt, contract and the immutable original message without editing its text |
| 4. Contract existence | [Chain-specific addresses](developer-start.md#contracts-and-supported-assets) | Confirm contract code at selected addresses; existence alone does not confirm implementation, roles or audited security |
| 5. Cross-chain delivery | [November 25 matched transfers](../evidence/bridge-matched-transfers-2026-11-25.md) | Choose one exact bridge ID and confirm both source and destination transaction receipts, rather than matching amounts |
| 6. Operational trust | [Architecture](architecture-products.md), [Baht Bus](baht-bus-bridge.md) | Identify sequencer, AnyTrust, verification, relaying, contract owner, gas sponsor and device authorization boundaries |

**Read-only by default.** Do not sign transactions, send tokens, operate privileged methods, or request production credentials as part of this review path.

## What counts as a finding

For every reproduced observation, include:

- **As-of time:** UTC date/time when observed, plus the relevant chain's block number and hash.
- **Source:** public URL, RPC endpoint or explorer; the chain ID must accompany every address.
- **Method:** exact read-only RPC method, ABI signature or command, along with non-sensitive parameters.
- **Result:** raw value or receipt reference, decoded interpretation and expected-versus-observed outcome.
- **Scope:** single snapshot, historical transaction, sampled transfers or complete index. Do not extrapolate a sample into a historical uptime, throughput or solvency claim.
- **Limits:** RPC errors, missing event ranges, block-time mismatch, unverified historical assertions or inaccessible private source.

A founder-provided receipt, a newly rerun public-chain check, and an independent security review are different evidence types. State which one the finding represents. In particular, *source block to destination block inclusion* is not wallet click-to-completion time or Ethereum proof-of-stake finality.

## Reviews to prioritize

This list orders existing documentation gaps; it does not add product features or replace the [complete evidence backlog](../evidence/verification-gaps.md).

| Priority | Review topic | First reproducible deliverable | Current boundary |
| --- | --- | --- | --- |
| P1 | Mainnet identity and genesis | Dated chain-5016 RPC chain ID, block-10 hash and transaction receipt readback | Commands and original founder receipt are published; a new independently witnessed snapshot is not yet indexed |
| P1 | Bridge deposit/withdrawal pairs | One exact-ID pair per direction, with block numbers, receipt statuses and log checks | Twelve selected pairs are already documented, but full-history coverage is not established |
| P1 | Contract inventory and roles | Chain-qualified contract list with verified ABI/source availability, code hash, and publicly readable permissions | Public addresses exist; current role review and independent audit have not been completed here |
| P1 | Backing and wrapped supply | Common UTC cutoff, both chain block hashes, all three asset balances and in-flight accounting | [Procedure exists](../evidence/reconciliation-method.md); numerical reconciliations are still outstanding |
| P2 | Orbit parent-chain posting | Reproduce the [December 16 receipt and contract checks](../evidence/batch-publication-2026-12-16.md#reproduce-the-checks) on your own node. Compare the [original archive](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md) and [incident record](../evidence/parent-chain-batch-posting-incident-2026.md). | Verify the delivery boundaries and reported settings. Separate the evidence for publication, payload retrieval, execution and settlement. |
| P2 | Vault authorization and recovery | Public deployment receipts and role matrix, separating owner, device, relayer, guardian and bot paths | Contracts and founder test activity are documented; full independent permission review is pending |
| P2 | Consumer QA / ChadBot | Dated, redacted Android testing and current service capability proof | Current products are described; not every integration has external verification |
| P3 | 2025 migration, burns and refunds | Complete chain-specific transaction ledger, with original-record provenance | [Archive-source register](../evidence/historical-provenance.md) exists; several totals require independent reconciliation |

## Community node reproduction

The [0.1.0 historical release record](node-runner-community-release-2026-12-07.md) documents founder-operated reconstruction. New installations are not requested. Review the [current safety and testing status](node-runner-status-2026-12-08.md) instead. Version 0.1.1 has controlled-lab authorization only; an external operator test is not yet established. Never share raw diagnostics publicly.

## Small daily documentation sessions

Aim for **one independently checkable improvement per session**. A practical session can be 20 to 30 minutes: pick one existing gap, collect or validate a single public-safe artifact, document the method and limitations, and open a narrow draft PR. A reviewer can make progress even when the result is a failed or unavailable read-only call, provided the failure is recorded accurately.

Suggested first seven sessions (order can change as evidence becomes available):

| Session | Bounded documentation task | Done when |
| --- | --- | --- |
| 1 | Publish this reviewer path | Readers can reach a clear, scoped verification checklist from the README |
| 2 | Chain identity and block 10 | A dated read-only chain/RPC result is captured with the exact block hash |
| 3 | Contract existence | Two or three contract code hashes and chain IDs are recorded with commands |
| 4 | Bridge receipts | Independently reread one deposit and one withdrawal pair from the published sample |
| 5 | Vault trust boundaries | Publish a concise owner/device/operator/guardian/bot role matrix, backed by deployed interfaces |
| 6 | Parent-chain publication | Reproduce the gap from the [two boundary transactions](../evidence/batch-publication-2026-12-16.md#mainnet-recovery) and identify the distinct evidence needed for settlement. |
| 7 | Evidence quality review | Check links, dates, changed statuses and unresolved claims; update the evidence backlog without hiding gaps |

Do not mark an item verified until its source and execution result are captured. Do not use market capitalization as a proxy for capital invested, bridge collateral or protocol revenue.

## Contributing

The [engineering update reference](engineering-workflow.md#updating-an-engineering-record) includes a short format for reporting a correction and linking the other affected documents.

Documentation fixes, minimal reproduction cases, questions about ABI/source verification and bounded independent checks are appropriate public contributions. Use GitHub pull requests or issues where available. Keep secrets, private server topology, private application source and other people's identifying information out of evidence submissions.

Start with [the current evidence index](../evidence/INDEX.md), and put unverified findings in [the backlog](../evidence/verification-gaps.md) until supported. No mainnet configuration, smart contracts, bots, production databases or nodes need to change for this documentation work.
