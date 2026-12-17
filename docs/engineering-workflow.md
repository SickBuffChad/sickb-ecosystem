# Engineering process and AI-assisted development

SickB was founded, architected, developed and is operated by **Joshua Spoehr, Owner and Founder of SickB Digital LLC, Systems Architect, Developer and Infrastructure Operator**. The project was developed while the founder continued full-time work and personally funded infrastructure and development.

As reported from Joshua Spoehr's GitHub activity display on **November 25, 2026**, the preceding one-year period recorded **2,561 GitHub contributions**. This is a dated activity metric, **not 2,561 commits**, merged pull requests, deployed features or a measurement of code quality. The contribution count has not been independently reproduced from a dated GitHub export in this portfolio.

## AI as a development tool

AI assistance has been part of SickB's engineering process beginning with GPT-4 and continuing with later coding and research models. The workflow uses AI to explore documentation, generate and compare implementation options, assist with debugging, create tests, review changes and prepare technical writing.

That does not transfer production authority or technical accountability to an AI system. The founder owns design decisions, decides what is deployed, operates the infrastructure and tests the actual user experience. Tool output is reviewed against contracts, source, chain state and runtime behavior, rather than accepted because it sounds confident.

Review work is separated from changes to production. A documentation investigation should not silently become a deployment, contract modification, wallet action, database edit or server restart. Sensitive configuration and private production source are not copied into public technical examples.

## Evidence-first engineering

A useful engineering record identifies the observed fault, environment, reproduction method, hypothesis, intervention, test result and remaining uncertainty. Where feasible, results are linked to independent public artifacts.

The [MetaMask Mobile case study](metamask-mobile-relay-recovery.md) is an example. It distinguishes Android background network policy observations from a separate controlled relay-channel recovery reproduction. The battery-setting workaround was verified on one physical Android device without changes to SickB production code. A wallet-side repair hypothesis remains an upstream candidate, not a completed patch.

The [Baht Bus transaction evidence](../evidence/bridge-matched-transfers-2026-11-25.md) uses unique transfer IDs and both chain receipts, rather than matching transfers by visual similarity or relying on UI times. It explicitly distinguishes blockchain inclusion from user signing and Ethereum finality.

## Updating an engineering record

When a later check changes an earlier claim, keep the original observation dated. Put the new evidence in one place and link to it from the affected pages. This lets a reader see what changed without mistaking a later result for something known at the time.

A short update can use the following format.

| Field | What to record |
| --- | --- |
| Date and scope | UTC observation time, network and chain ID, block number and hash, or the software version and environment for an offchain test |
| Earlier finding | Link to the original report and identify the claim or open question |
| New result | What was checked, how the evidence was obtained and the exact result, with units and any corrected figure |
| Reproduction | Public receipts, downloadable data, relevant source revision and the read-only steps to repeat the check |
| Limits | What remains unknown and what would settle it |
| Related pages | Link the affected reports and update the [evidence index](../evidence/INDEX.md) and [open questions](../evidence/verification-gaps.md) |

### Example update

**December 16, 2026 · Arbitrum One (42161).** The [December 2 archive review](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md) left the receipt for batch #1510 open. The [public RPC follow-up](../evidence/batch-publication-2026-12-16.md#mainnet-recovery) confirmed the receipt and measured 55 days, 8 hours, 8 minutes and 39 seconds to #1511. The receipts establish when publication stopped advancing. The initial cause remains open.

For a later snapshot, cite a new cutoff and keep earlier data files available. Check the [incident narrative](batch-posting-recovery-2026-11-09.md), [architecture](architecture-products.md), [history](history.md) and [review guide](independent-review.md) for claims the evidence changes. A link to the dated result is usually enough. Preserve the author's account in dated journal entries.

For articles also published on SickB, compare the public page with its source revision, including tables, internal links and downloads. Preserve any separately published editorial changes. Keep credentials, private infrastructure details and unpublished application code out of the evidence.

## Engineering responsibilities

- Design and implementation: founder-directed architecture and changes, assisted by AI tools where useful.
- Verification: chain-specific IDs, receipts, block hashes, reproducible scripts, manual device testing and documented constraints.
- Review: inspect assumptions, test failure modes and label the boundaries of internal and independent checks.
- Publication: remove secrets and personal details; publish the result with enough provenance for a reviewer to reproduce the non-sensitive portion.
- Operations: monitor, reconcile and recover the running chain and applications. Operation is ongoing work, not proof of infallibility.

Independent technical scrutiny and collaboration are welcome, particularly where they can detect mistakes or turn operational experience into knowledge useful to other EVM developers.

The December 8 Node Runner review illustrates why a working demonstration, passing automated tests and separate AI-tool verification are not substitutes for native acceptance or a third-party human audit. See [current Node Runner status](node-runner-status-2026-12-08.md).

No statement in this workflow should be read as a claim that generated code is automatically safe, that all code has been audited, or that private production repositories are available to the public.
