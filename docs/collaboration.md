# Engineering roadmap and collaboration

**Planning baseline: December 2, 2026**  
**SickB Digital LLC | SickB Chain (5016) | Arbitrum Orbit AnyTrust L3**

SickB Chain and its applications are operating products, not a proposed chain launch. The immediate engineering objective is to make those systems **reliable, independently inspectable, safe to maintain, and sustainable to operate** before adding nonessential features.

This is the project's current founder-directed **engineering priority order**, not a public promise of release dates, a claim of completed auditing, or authorization to alter production systems. Changes to live infrastructure, smart contracts, bots, governance authorities, wallet permissions and customer-facing releases require explicit founder approval and separate testing.

## What is already running or documented

| Area | Current baseline | Important limitation |
| --- | --- | --- |
| Network | Live SickB Arbitrum Orbit AnyTrust L3, chain ID 5016, parented to Arbitrum One 42161 | Founder-operated sequencer and AnyTrust assumptions remain part of the trust model |
| Infrastructure | Self-operated Ethereum execution/consensus, Arbitrum One Nitro, SickB L3 and AnyTrust services | Operating infrastructure does not imply high availability or independent fault tolerance |
| Assets and applications | Mainnet Baht Bus routes for SICKB, WETH and USDC; DEX, SickPad, Vault and Social | Working routes and founder tests do not establish full historical reconciliation or security certification |
| Product Zero | Android app in Google Play internal testing | General Play production release and broad device compatibility are not established |
| ChadBot and trading bots | Existing bot and AI integrations are in use, with operational status varying by component | Each integration and trade-reporting result still needs its own evidence |
| Public engineering record | [PR #5](https://github.com/SickBuffChad/sickb-ecosystem/pull/5) merged with a read-only Arbitrum One recovery receipt and calldata reconciliation | Independent second-source checking and full L3 rederivation remain outstanding |

### Completed evidence milestone: 55-day batch backlog recovery

The [November 9 incident report](batch-posting-recovery-2026-11-09.md) and [archive reconciliation](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md) now document **16 successful Arbitrum One batch transactions** covering batches **#1511 to #1526**, included over **7 minutes, 30 seconds**. The recovered calls declare continuous message-count boundaries from **111,118 to 306,979 exclusive**, or **195,861** messages. The review recorded **17 matching accumulator equality checks**, including both stored endpoints.

This milestone closes the task of publishing the founder-supplied **transaction-level recovery record**. It does **not** close the incident's original September root-cause investigation, prove all historical L3 block hashes independently, establish a production watchdog, or constitute a third-party security audit.

The 195,861 result corrects an earlier founder report of 195,860 by one message. Both figures remain attributed and reconciled rather than silently rewritten.

## Active engineering priorities

Status terms are deliberately narrow: **Documented** means a bounded evidence record is published; **Active** means work is underway or previously requested, not that a release is complete; **Open** means a known verification or implementation gap. An item becomes complete only with reproducible evidence and the required founder review.

| Priority | Workstream | Current state | Next bounded deliverable | Completion gate |
| --- | --- | --- | --- | --- |
| **P0** | Parent-chain posting reliability and incident prevention | **Recovery documented; monitoring not verified as deployed** | Read-only batch-poster health specification with backlog depth, oldest unpublished message age, parent inclusion lag, AnyTrust availability, RPC failure state and alert routing; separately establish September interruption cause | Dated monitoring configuration review, simulated stall detection, alert-delivery proof, on-call/runbook owner and recovery procedure; no production changes without approval |
| **P0** | Baht Bus bridge integrity and backing | **Mainnet working; sampled matched transfers documented** | Complete historical transfer-ID match across supported routes; dated SICKB, WETH and USDC lockbox versus wrapped-supply reconciliation including in-flight transfers and fees | All eras covered or gaps itemized; both chain block hashes, raw query methods, effective fee readings and exceptions published |
| **P0** | Vault trust boundaries and security review | **Mainnet contract system and founder-tested passkey actions; independent review open** | Chain-qualified deployment/role matrix for owner, device, factory, executor, relayer, guardian and bot authority; reproduce security tests without privileged changes | Scope, test evidence, identified risks, mitigations and founder sign-off documented before expanding supported actions |
| **P1** | Product Zero and mobile reliability | **Android internal testing; device coverage and wallet handoff issues remain** | Release-readiness matrix for sign-in, passkeys, Vault send/swap, bridge in both directions, Social and app lifecycle behavior across real devices | Repeatable test journeys, exact versions/devices, known defects and rollback/support decision recorded before public distribution |
| **P1** | Production bot telemetry and activity reporting | **DCA/MM operation reported; historical trade reporting has required repair** | Reconcile bot buy/sell totals and realized/unrealized reporting against Vault balances, actual transaction receipts and the trade ledger, without counting wallet holdings as bot inventory | Accurate compact mobile/desktop activity views, no misleading performance claims, observed versus derived numbers labeled and verified before new bot strategies |
| **P1** | Independent reviewer and integration readiness | **Developer documentation and recovery receipt archive published** | Second-source parent-chain verification, last pre-gap batch #1510 receipt, original/restored SequencerInbox timing reads, contract-code/role references and independently repeatable bridge samples | Each review claim has timestamp, chain, block hash, exact call, outcome and limitations; external feedback triaged |
| **P2** | ChadBot service and knowledge evidence | **Live product capabilities described; integration-by-integration verification incomplete** | Inventory active read-only data connections, memory provenance and service health; separate implemented, tested and aspirational capabilities | Dated test results and bounded, public-safe capability description; no promises of autonomous operational authority |
| **P2** | Governance and long-term operations | **Governance framework under development; stewardship not transferred** | Document current operator cost categories, authority boundaries, decision rights, possible shared funding and draft community decision process | A reviewable proposal and actual vote or authorized decision before changing keys, contracts, custody or funding commitments |
| **P3** | Historical token, migration and sale evidence | **Founder archive and selected transaction references exist** | Reconstruct complete 2025 migration, Ethereum burn and sale-refund ledgers with chain-qualified transaction references | Do not present full burns, refund completeness or migration totals as verified until comprehensive ledgers reconcile |

Work remains **reliability first**. Additional bot strategies, consumer features, entertainment ideas and new partnerships must not displace unresolved posting surveillance, bridge accounting, Vault trust review or Product Zero release gates.

## Working sequence and decision gates

These are planning windows, not promised launch dates. Dependencies may move work between windows.

| Window | Intended engineering emphasis | Decision or evidence gate |
| --- | --- | --- |
| **December 2026** | Stabilize Product Zero and mobile handoff behavior; establish a credible publication-stall watchdog review; advance three-asset bridge accounting; package independent recovery checks | Avoid claiming production monitoring, broad mobile compatibility or audited backing until the underlying tests exist |
| **January to February 2027** | Address outstanding Product Zero acceptance criteria, Vault trust documentation, bot reporting accuracy, developer integration readiness, and governance/cost/authority preparation | Review residual production risk and what operating obligations a community or partner could realistically assume |
| **March to April 2027: founder planning decision window** | Bring forward a documented long-term funding and stewardship decision, potentially including a first community governance proposal | Continue founder funding, transfer *specified* obligations under authorized governance, or plan an orderly reduction of operations according to the actual decision. No transfer or shutdown is being announced by listing this gate |

The founder's application to the **Arbitrum Foundation ARB02 Mentorship Program** was submitted in November 2026 with this public repository as supporting context. **No acceptance or external commitment is assumed.** Mentorship and partner discussions can inform the priorities above but do not replace engineering evidence or the sustainability decision.

## What counts as complete

A roadmap item should move from **Open** or **Active** to **Documented / verified within scope** only when its record includes:

1. A dated observation, named environment and chain ID, including block number and hash for onchain evidence.
2. The exact read-only commands, transaction IDs, deployed contract interfaces, device/build versions or reproducible test procedure needed for the claim.
3. Expected versus observed results, remaining defects and explicit limitations.
4. Independent reviewer evidence where independent verification is claimed; founder-run tests must be labeled as founder-run.
5. Founder approval for deployments, user-facing release transitions, signing authority, custody, governance or production configuration changes.

Evidence review never implies permission to restart servers, submit transactions or access private repositories. The [verification-gap register](../evidence/verification-gaps.md) is the detailed proof backlog and should stay synchronized with this roadmap.

## Collaboration opportunities

Outside developers can review the [network and deployed products](architecture-products.md), independently repeat [read-only RPC checks](developer-start.md), assess [published bridge transfers](../evidence/bridge-matched-transfers-2026-11-25.md), check the [batch recovery archive](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md), inspect [Vault authorization boundaries](architecture-products.md#bridge-and-vault-trust-boundaries), and submit bounded findings against the [independent reviewer guide](independent-review.md).

A useful report includes a chain ID, transaction or event reference, UTC block timestamp, command or device version, expected/observed outcome and distinction between reproduced evidence and speculation. Do not publish private keys, credentials, privileged server configuration, session tokens, private user records or another user's wallet-linked personal data.

The public repo is a technical reference and invitation to scrutiny, not a grant of privileged access or a statement that all production source is publicly licensed.

## Longer-term vision, not current commitments

The historical founding record includes discussions of a Sick Buffalo DAO, project-specific subDAOs, community-operated infrastructure, entertainment, real-world assets and a future Sick Buffalo Bar. These remain [historical ambitions](history.md), not active releases or delivery commitments created by this roadmap.

## Technical heritage and contact

Ethereum, Arbitrum One, Arbitrum Orbit/Nitro, Offchain Labs and the wider open-source engineering community provided the core technology SickB builds upon. SickB's own contribution lies in its integration, operations, bridge, applications, incident recovery and maintenance of a working network.

Start with the [README](../README.md), the [evidence index](../evidence/INDEX.md) and [independent review guide](independent-review.md). Use focused public GitHub issues or the project's confirmed public contact channels at [sickb.io](https://sickb.io). The submitted mentorship application should not be represented as accepted until confirmed.
