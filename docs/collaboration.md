# Existing priorities and collaboration

SickB Digital LLC submitted an application to the Arbitrum Foundation ARB02 Mentorship Program in November 2026, according to the founder. The application included this public repository. Submission is not an acceptance decision.

The project seeks collaboration, adoption, experienced technical and commercial guidance, and an operating model that can support the chain and its applications for the long term. Financial support would be welcome, but it is not the primary motivation for seeking mentorship.

## Current focus

These items are already part of the project's documented work. They do not add new products or expand the technical roadmap.

| Area | Present position | Near-term work already identified |
| --- | --- | --- |
| Consumer onboarding | Live Social website, bridge, Vault workflows and Android internal testing | Improve reliability and complete broader internal device testing before general distribution |
| Bridge evidence | Sampled exact-ID mainnet receipts published | Complete historical matching and dated collateral/fee reconciliation |
| Infrastructure operations | Self-operated nodes, sequencer, reconciled batch recovery and [Windows 0.1.0 historical demonstration](node-runner-community-release-2026-12-07.md) | [0.1.1 controlled lab testing](node-runner-status-2026-12-08.md) before inviting new installations |
| Security | Contract-level checks and founder mainnet tests documented | Broader independent security review and transparent permission documentation |
| Ecosystem collaboration | Orbit L3, DeFi interfaces, community tools and public portfolio | Connect with developers and partners on integration, user adoption and useful technical contributions |
| Governance | Framework under development | Continue existing work toward community stewardship without representing future multisig custody as live |

No new release commitments, milestones or feature expansions are made by this document.

## Earlier founder-led ecosystem vision

Founder and community records from 2025 include ideas for a Sick Buffalo DAO, project-specific subDAOs, community-operated nodes and validator participation, entertainment, RWA integration, and a future Sick Buffalo Bar. These discussions preceded the current deployed product portfolio and are recorded in the [founding history](history.md) and [historical provenance register](../evidence/historical-provenance.md).

These were long-term ambitions in the ARB02 documentation effort. Windows 0.1.0 was distributed experimentally; new installation requests are paused pending testing of the corrected candidate. active validation, public profile pairing and the other ambitions remain separate, uncommitted work.

## Suitable collaboration paths

External developers can review the [architecture](architecture-products.md), reproduce [published receipts](../evidence/INDEX.md), check [network compatibility](developer-start.md), investigate non-sensitive [MetaMask transport findings](metamask-mobile-relay-recovery.md), and suggest bounded integrations or documentation corrections.

Reviewers can point out mistakes without needing privileged access. Where a task depends on private source, contracts, infrastructure or credentials, access must be separately authorized and scoped. This public repository does not grant access to those systems.

Useful contributions include a reproducible issue report with chain ID, exact transaction or event reference, expected and observed behavior, device/version when relevant, and a clear distinction between reproduced results and speculation. Do not include private keys, session tokens, secret RPC endpoints, private server logs or another user's personal information.

## Technical heritage and acknowledgements

Ethereum's contracts and settlement infrastructure, Arbitrum One's parent-chain services and the Arbitrum Orbit/Nitro technology created the foundation on which SickB Chain was built. The work of Offchain Labs and the broader open-source community deserves explicit recognition.

SickB's contribution is its own integration, operations, bridge, consumer tools and the engineering lessons from real failures. That contribution should be evaluated on evidence and maintained functionality rather than token market capitalization.

## Contact and review

Start with this [repository's README](../README.md) and [evidence index](../evidence/INDEX.md). For collaborative work, open a focused GitHub issue if issue submissions are available or use the project's confirmed public contact channels at [sickb.io](https://sickb.io). A public repository does not imply that production code is released under an open-source license.

The foundation mentorship application has been submitted, but SickB's participation, eligibility outcome and external partnerships should not be presented as approved until independently confirmed.
