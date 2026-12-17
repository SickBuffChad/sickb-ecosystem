# Engineering evidence index

This is the entry point for reviewers who want transaction hashes, dates, contract addresses and the limits of what has been established. For a practical read-only checklist and a sequence of small reproducible review tasks, use the [independent developer review guide](../docs/independent-review.md). The public repository is an engineering portfolio, not a replacement for onchain verification or a completed independent security audit.

## Evidence inventory

| Topic | Published material | Evidence currently available | Gap or qualification |
| --- | --- | --- | --- |
| Founding transaction, June 3, 2026 | [Block-10 dedication and receipt](genesis-block-10.md) | Chain 5016 block, transaction hash, genesis contract, message and message hash | Original receipt was provided from founder records; readers can query RPC independently |
| Orbit mainnet architecture | [Architecture and products](../docs/architecture-products.md), [developer network settings](../docs/developer-start.md) | Chain ID, public RPC, deployment epoch, documented node/client roles | External parent-chain deployment identifiers and a dated complete topology evidence package remain to be published |
| Ethereum to SickB bridge | [Baht Bus architecture](../docs/baht-bus-bridge.md), [ten matched transfers](bridge-matched-transfers-2026-11-25.md) | Exact deposit IDs, L1/L3 transaction hashes and inclusion timestamps | Ten-transfer set is a selected test sample, not a full-history coverage claim |
| SickB to Ethereum bridge | [Matched transfers](bridge-matched-transfers-2026-11-25.md) | Exact withdrawal IDs, release calldata matches, ERC-20 transfer logs and successful Ethereum receipts | Full-history release matching and all-route outstanding reconciliation remain pending |
| Post-workaround mobile tests | [MetaMask case study](../docs/metamask-mobile-relay-recovery.md), [two further matches](bridge-matched-transfers-2026-11-25.md#post-workaround-physical-device-follow-up-two-additional-transfers) | Founder-identified mobile journeys with 22-second deposit and 59-second withdrawal inclusion-to-inclusion times | Does not show wallet tap-to-completion or causal improvement in chain latency |
| Collateral and wrapped supply | [Read-only reconciliation method](reconciliation-method.md) | Contract/asset references and a repeatable measurement procedure | No independently completed dated three-asset numerical reconciliation is published |
| Withdrawal fee | Mainnet website config specifies 25 bps (0.25%); [registry ABI / read-only procedure](reconciliation-method.md) | Public deployment references and documented registry `getToken(address)` ABI | The effective live V2 contract setting has not been independently read during this review; do not treat an unrelated route field as proof |
| Parent-chain batch-posting recovery | [November 9 report](../docs/batch-posting-recovery-2026-11-09.md), [December 2 archive](arb-one-recovery-archive-reconciliation-2026-12-02.md), [16 receipts](arb-one-recovery-batch-events-2026-12-02.md), [cost snapshot](parent-chain-batch-posting-incident-2026.md) and [December 16 reference](batch-publication-2026-12-16.md#mainnet-recovery) | Public RPC reads matched the owner transaction, all 16 recovery transactions and the adjacent deliveries. The gap lasted 55 days, 8 hours, 8 minutes and 39 seconds. Recovery covered 195,861 declared messages in 7 minutes 30 seconds. | Initial cause, full historical comparison, settlement and monitoring evidence remain open. The larger timing window was still in effect at the cutoff. |
| AnyTrust publication | [Signature counts](batch-publication-2026-12-16.md#committee-signatures), [batch ledger](data/arb-one-publications-2026-12-16.csv) and [timing samples](data/arb-one-timing-2026-12-16.csv) | Through Arbitrum One block 533,981,953, all 2,370 non-initial batches had valid two-of-three certificates. The June testnet used full data before a two-of-two registration. | Check operator independence, historical retrieval and automatic fallback under isolated test conditions. |
| Node reconstruction and recovery | [December 3 reconstruction](../docs/independent-mainnet-reconstruction-2026-12-03.md), [December 6 overnight recovery](../docs/node-lab-overnight-recovery-2026-12-06.md), [December 7 public release](../docs/node-runner-community-release-2026-12-07.md) | Founder laptop V3 resume (1,031 published blocks); verified package identity and first physical Windows 0.1.0 reconstruction through block 378,625 with HUD-reported matching history | [December 8 safety notice](../docs/node-runner-status-2026-12-08.md): new 0.1.0 installs discouraged; 0.1.1 controlled lab only; physical acceptance pending |
| Windows in-place migration | [December 9 physical evidence](windows-node-migration-2026-12-09.md) | 0.1.0 → 0.1.3, interrupted maintenance recovered, saved block 380,497, following block 381,279, safe and historical MATCH | One founder-operated test; fresh install, restart, Linux and third-party acceptance pending; no public rollout |
| Vault contracts and tests | [Contract address list](../docs/developer-start.md), [product boundaries](../docs/architecture-products.md) | Three public contract addresses; founder records of 195 passing fork checks and deployed-code matching | Publish safe test-run provenance, deployment transactions and independent review scope; no full third-party audit |
| Android Product Zero | [Current product status](../docs/architecture-products.md) | Founder-operated Google Play internal testing and mainnet user journeys | Redacted Play internal release evidence and broader device QA not yet included |
| ChadBot V3 | [Current product status](../docs/architecture-products.md) | Historical memory, web research and read-only blockchain capabilities documented in project records | Deployed integrations and scheduled/proactive services should be validated separately |
| Migration, cancellations and reported burns | [Founder history](../docs/history.md), [original-record provenance](historical-provenance.md) | Archived founder announcements, one PinkSale participant's refund acknowledgement, GemPad refund instructions, and two reported September 2025 burns; [Ethereum SICKB token](https://etherscan.io/token/0x8172e2Ff7009483ff98c24Bd639C8078caCED9a3) supplies the chain-specific contract reference | Full ETH refund ledger, complete migration register, and independently reproduced burn events/totals remain in the [verification backlog](verification-gaps.md) |

## Known onchain references

The reference addresses below are chain-specific; verify contract code, transaction receipts and state with a fresh read-only RPC before drawing conclusions.

| Chain | Contract or record | Reference |
| --- | --- | --- |
| Arbitrum One 42161 | [SickB SequencerInbox](batch-publication-2026-12-16.md) | [0x7d3a5b12568dd638e339fadf38374bb67916ee41](https://arbiscan.io/address/0x7d3a5b12568dd638e339fadf38374bb67916ee41) |
| SickB 5016 | Genesis dedication | Block 10, tx 0xaf525995884b1c6f0b0086ff5554ec952523d095ce2dbc3f66d213954da99ab8 |
| SickB 5016 | SickBGenesis | 0x86734D2fc365231b8502254e08aE635Ae949DA0A |
| Ethereum 1 | Baht Bus lockbox | [0x86734D2fc365231b8502254e08aE635Ae949DA0A](https://etherscan.io/address/0x86734D2fc365231b8502254e08aE635Ae949DA0A) |
| SickB 5016 | V2 deposit minter | 0xb8a3f62407df7d605915ff7dbd2301cf0bdf557d |
| SickB 5016 | V2 withdrawal bridge | 0xd5583d37a84fB3ffDa3395334F3E5c714Ffb64f7 |
| SickB 5016 | Vault Devices | 0x483D8267cd21c3733d21e27be063163B2fA7beDD |
| SickB 5016 | Vault Executor | 0xfE329B2Fe4a5b1cCb945abb965a538E19590d2a9 |
| SickB 5016 | Vault Factory | 0x443f069f778F0080Bd704aD9212D9232441A2818 |

For historic token supply and burn checks, use the [Ethereum SICKB ERC-20 contract](https://etherscan.io/token/0x8172e2Ff7009483ff98c24Bd639C8078caCED9a3) as the canonical chain-1 address, decode transfer logs and compare reported dead-address balances with historical block state. The [historical provenance register](historical-provenance.md) distinguishes original founder records from independently reproducible transactions. No unverified burn aggregate is presented as an onchain finding.

The same hexadecimal contract address occurs as SickBGenesis on SickB Chain and as the lockbox on Ethereum. An address alone is insufficient to identify a contract.

See [developer start](../docs/developer-start.md) for the supported asset tokens and additional onchain references.

## What the matched samples establish

The [November 25 sample](bridge-matched-transfers-2026-11-25.md) contains five latest indexed L3 deposit mints and five latest L3 withdrawal initiations selected at the time of inspection, all matched to Ethereum by exact bridge IDs. Across that selected sample, the median source-inclusion to destination-inclusion time was 45 seconds and 7 of 10 completed in under 60 seconds. These are not representative of all mainnet traffic and do not establish Ethereum consensus finality.

Two later user-identified post-workaround mobile tests also have cross-chain matches: 9,351.5625 SICKB Ethereum to SickB in 22 seconds and 997,500 SICKB net SickB to Ethereum in 59 seconds. The bridge worked as designed when the Android wallet communication obstacle was removed; the evidence does not show the workaround reduced underlying bridge settlement latency.

The L1 matches were checked for successful receipts and matching canonical block hashes. The L3 side of those matching runs used a confirmed activity indexer; fresh independent receipt checks for each L3 event were not included in the same script. These are verifiable proof references, not audit certification.

## Accounting and operating claims

Token market capitalization, if referenced in older community posts, is not the same as money invested, protocol revenue, locked collateral, corporate spending, net asset value or bridge economic activity. No market-cap figure is used in this portfolio as a proxy for financial resources committed to the ecosystem.

A backing assertion requires a dated Ethereum lockbox balance and SickB wrapped supply for each asset, plus in-flight transfers, fee reserves, contract-era coverage and a common time cutoff. See [reconciliation method](reconciliation-method.md).

The [December 16 reference](batch-publication-2026-12-16.md) measures a gap between successful postings. Publication timestamps alone cannot establish sequencer uptime, the first failed attempt or settlement.

## Source quality and contribution

Evidence is labeled as one of the following: a public onchain artifact, an owner-operated read-only measurement, an internal engineering result, or a historical founder/community report. Do not silently promote the latter categories into independent audit findings.

Use the [engineering update reference](../docs/engineering-workflow.md#updating-an-engineering-record) when a new result changes a previous claim.

Missing evidence, correction requests and reproducible read-only checks can be proposed through the public repository review process. Read [verification gaps](verification-gaps.md) before proposing a new performance, collateral or security claim.
