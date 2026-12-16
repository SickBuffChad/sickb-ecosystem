# Sick Buffalo (SickB)

Sick Buffalo began as a community token in January 2025. It now operates SickB Chain, a live Arbitrum Orbit AnyTrust Layer 3 on Arbitrum One, with an Ethereum asset bridge and applications built around trading, launch infrastructure, Social and smart-contract Vaults.

This repository is the **current official engineering documentation and public technical reference** for [SickB Digital LLC](https://sickb.io). It describes the deployed systems, integration boundaries, historical records and supporting evidence. Production application source and privileged operational materials remain private.

Project lead: **Joshua Spoehr, Owner and Founder of SickB Digital LLC, Systems Architect, Developer and Infrastructure Operator**. SickB has been self-funded and developed with AI assistance beginning with GPT-4, under Joshua's direction and testing. His GitHub contribution activity was reported as **2,561 contributions for the preceding year on November 25, 2026**. This is a founder-provided GitHub activity figure, not a commit count or a count of deployed changes. Ethereum, Arbitrum and Offchain Labs provided the technology on which SickB Chain was built.

**December 8, 2026 safety update:** Windows Node Runner 0.1.0 is experimental and is not recommended for new installations. Review found incomplete Windows drive isolation and unsafe removal of unrecorded files. If you already installed 0.1.0, do not run its uninstaller or rerun the installer; contact SickB engineering for version-specific guidance. Version 0.1.1 is a private test candidate cleared only for a disposable Windows lab. Native Windows acceptance is pending.

[Current Node Runner status and limitations](docs/node-runner-status-2026-12-08.md).

**December 9, 2026 follow-up:** A single founder-operated Windows test successfully migrated from 0.1.0 through an interrupted 0.1.2 update to 0.1.3, loaded saved blockchain state and returned to verified published-history status. This is not a public replacement release. See the [physical migration evidence](evidence/windows-node-migration-2026-12-09.md).

## Start here: five areas

| Area | First document | What you will find |
| --- | --- | --- |
| 1. History and founding story | [Our history](docs/history.md) | Sick Buffalo's origins, voluntary migration, original founder records, reported refunds and burns, and the founding dedication |
| 2. Architecture and deployed products | [Architecture and products](docs/architecture-products.md) | Orbit topology, self-operated nodes, Baht Bus, DEX, Vault, Social, Android and ChadBot |
| 3. Developer onboarding and integration | [Developer start](docs/developer-start.md) | Chain settings, public RPC, contract addresses, gas sponsorship, read-only checks and integration boundaries |
| 4. Verifiable engineering evidence | [Evidence index](evidence/INDEX.md) | Genesis receipt, matched L1/L3 transfers, mobile debugging, proof gaps and reserve-reconciliation method |
| 5. Roadmap and collaboration | [Current priorities and collaboration](docs/collaboration.md) | Existing milestones, integration opportunities, technical review and mentorship objectives |

A developer unfamiliar with SickB can follow the [independent developer review guide](docs/independent-review.md), which starts with chain identity and read-only transactions, identifies trust boundaries, and links each outstanding proof requirement to the existing evidence backlog.

## What exists today

| System | Current position |
| --- | --- |
| SickB Chain | Live since June 3, 2026. Arbitrum Orbit AnyTrust L3, chain ID 5016, parented to Arbitrum One |
| Infrastructure | Founder-operated Ethereum Reth and Lighthouse nodes, Arbitrum One Nitro node, SickB sequencer and AnyTrust services |
| Community Node Runner | Windows 0.1.0 reconstructed published history on the founder's laptop; new installations discouraged after review. 0.1.3 completed one founder-operated in-place Windows migration and saved-state recovery; no public rollout. Linux demonstrated; external acceptance pending |
| Baht Bus Bridge | Mainnet Ethereum to SickB asset routes in both directions for SICKB, WETH and USDC; supported flows incorporate gSICKB sponsorship |
| SickB DEX | Mainnet trading and swap interfaces |
| SickPad | Deployed founder-launch infrastructure; general third-party adoption should not be assumed |
| SickB Vault | Owner-controlled contracts with mainnet-tested, passkey-authorized supported sends and swaps |
| SickB Social | Live wallet-linked social and discovery application |
| Herd Radio and Herd Studio | Browser-based creative exploration of SickB block history; listening, composition and local audio export without a wallet or gas. [User guide](docs/herd-radio-studio.md) · [Engineering boundaries](docs/herd-music-architecture.md) |
| Android Product Zero | Google Play internal testing, not a claim of general public Play distribution |
| ChadBot | Community memory, research and read-only blockchain functionality; some operational integrations still require individual validation |
| Explorer and governance | Chain-explorer entry point and governance work in progress; future treasury stewardship is not described as already deployed |

The bridge is a specific Ethereum asset-service connection. Arbitrum One is SickB's parent chain, not an intermediate Baht Bus asset hop.

~~~text
ASSETS                                CHAIN ARCHITECTURE

Ethereum canonical tokens            Ethereum
       |                                   |
Ethereum Baht Bus lockbox              Arbitrum One
       |                                   |
Independent verification               SickB Orbit L3
       |                               AnyTrust + sequencer
SickB wrapped tokens
       |
DEX / Vault / Social / SickPad
~~~

The architecture uses a single-operator sequencer and committee-based data availability assumptions. Smart contracts and services are not represented as independently audited or fully decentralized.

## History worth preserving

The [SickB Founder Journal](founder-journal/README.md) preserves dated first-person development accounts and reflections, separately from formal engineering documentation and verification evidence.

When Pepe Unchained's infrastructure changed in 2025, SickB holders voluntarily entrusted legacy tokens to Joshua for a manually checked 1:1 Ethereum migration. Founder announcements and a participant's receipt confirmation are preserved in the project archive. The complete wallet-by-wallet reconciliation is still an evidence task.

PinkSale and GemPad were discontinued. The original community record includes a PinkSale refund acknowledgement and instructions for GemPad participants to obtain refunds; confirming the full ETH returned to all participants requires the underlying sale and refund transactions. September 2025 founder announcements also describe two 250-million-SICKB Ethereum-era burns. The larger historical burn total remains subject to complete ERC-20 event reconstruction rather than being presented as verified supply.

The chain's first deliberate application transaction, on June 3, 2026 in mainnet block 10, preserved a message written to the community on May 29:

> The blocks can drop, and the goal can be reached.

The [full dedication and chain-specific receipt](evidence/genesis-block-10.md) remain unchanged.

In December 2025, Joshua lost a phone containing wallet and authentication access. That experience helped shape the later Vault principle: a device may authorize a specific action while ownership of the assets remains with the original owner wallet. The project's early discussions also proposed DAO governance, subDAOs, community infrastructure participation, entertainment, RWA projects and a Sick Buffalo Bar. Those are historical ideas, not claims of deployed functionality or new commitments.

Read the [founding history](docs/history.md), the [original-record provenance register](evidence/historical-provenance.md), and the [verification backlog](evidence/verification-gaps.md).

## Engineering evidence you can inspect

- [December 9 Windows migration evidence](evidence/windows-node-migration-2026-12-09.md) and [The Node Came Back](founder-journal/2026-12-09-the-node-came-back.md) document the interrupted update recovery, package verification and return to green.

- [December 7 community node release](docs/node-runner-community-release-2026-12-07.md) records the verified package identity, first physical 0.1.0 Windows reconstruction through block 378,625 and remaining recovery and third-party acceptance gates. See the [December 8 safety update](docs/node-runner-status-2026-12-08.md) before considering any installation.

- [December 6 Node Lab overnight recovery](docs/node-lab-overnight-recovery-2026-12-06.md) records the founder's V3 laptop lid-resume test, 1,031 published blocks recovered and limitations. See also [December 3 genesis reconstruction](docs/independent-mainnet-reconstruction-2026-12-03.md).

- [Baht Bus architecture](docs/baht-bus-bridge.md) covers both directions, verification roles, gas sponsorship, the L3 atomicity boundary and the Ethereum lockbox.
- [November 25 cross-chain transaction evidence](evidence/bridge-matched-transfers-2026-11-25.md) records ten selected exact-ID matches and two later mobile follow-ups, with source and destination transaction hashes and UTC block timestamps. The first ten had a 45-second median inclusion-to-inclusion time. This is a test sample, not a performance guarantee.
- [MetaMask Mobile relay recovery](docs/metamask-mobile-relay-recovery.md) documents the controlled communication failure reproduction and a verified Android background-network workaround on one physical device. The bridge continued to work as designed; no SickB production changes were necessary for the successful post-workaround tests.
- [55 Days Behind](docs/batch-posting-recovery-2026-11-09.md) explains how the operator recovered 195,861 declared messages after publication stalled. The [December 2 reconciliation](evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md) records the original archive checks.
- [Batch publication and AnyTrust fallback](evidence/batch-publication-2026-12-16.md) adds the December 16 public RPC checks, a downloadable ledger, the exact publication gap and the timing settings before and after recovery.
- [Genesis block 10](evidence/genesis-block-10.md) preserves the immutable dedication and transaction fields.
- [Collateral reconciliation procedure](evidence/reconciliation-method.md) explains how to compare Ethereum lockbox balances with SickB wrapped supply and in-flight transactions without inventing a reserve total.
- [Outstanding verification gaps](evidence/verification-gaps.md) tracks the cause of the stoppage, historical replay, fallback testing, collateral evidence and other open work. Use the [engineering update reference](docs/engineering-workflow.md#updating-an-engineering-record) when new evidence changes an existing claim.

Market capitalization is not corporate funding, bridge locked value, protocol revenue or an estimate of capital invested in SickB. Those measures must be evidenced independently.

## Network and public references

| Resource | Reference |
| --- | --- |
| Chain ID | 5016 (0x1398) |
| Native gas | gSICKB |
| Public SickB RPC | https://rpc-mainnet.sickb.io |
| Mainnet explorer | [SickB Scan](https://sickb.io/explorer), labeled SickB Chain mainnet, chain ID 5016 |
| Ethereum lockbox, chain 1 | [0x86734D2fc365231b8502254e08aE635Ae949DA0A](https://etherscan.io/address/0x86734D2fc365231b8502254e08aE635Ae949DA0A) |
| Main product | [sickb.io](https://sickb.io) |
| Community node status | [Current testing and safety notice](docs/node-runner-status-2026-12-08.md) |
| Ethereum asset bridge | [sickb.io/bridge](https://sickb.io/bridge) |
| Developer contract list | [Chain-specific mainnet references](docs/developer-start.md#contracts-and-supported-assets) |

The [mainnet explorer](https://sickb.io/explorer) identifies SickB Chain as chain **5016** and displays recent mainnet blocks and transactions. For reproducible checks, use the [read-only RPC instructions](docs/developer-start.md) and exact transaction hashes.

## Collaboration and mentorship

SickB has submitted an application to the Arbitrum Foundation **ARB02 Mentorship Program** and has publicly announced this repository. Submission does not imply acceptance.

The immediate priorities are developer collaboration, user adoption, outside scrutiny, practical guidance and a sustainable operating model. Financial support would be welcome but is not the primary reason for applying.

Read [current collaboration priorities](docs/collaboration.md) and [our AI-assisted engineering workflow](docs/engineering-workflow.md) before proposing work. This portfolio does not publish private deployment code, signing infrastructure or credentials, grant an unstated software license, or authorize changes to live services.

No third-party security audit of the entire ecosystem is claimed. Corrections and independently reproducible observations are welcome.

SickB Digital LLC | [sickb.io](https://sickb.io)
