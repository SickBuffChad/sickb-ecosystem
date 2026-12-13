# Herd Radio and Herd Studio: engineering reference

**December 2026 · Public architecture and integration boundaries**

[User guide](herd-radio-studio.md) · [SickB architecture and products](architecture-products.md) · [Founder journal: History Becomes Music](../founder-journal/2026-12-13-history-becomes-music.md)

Herd Radio and Herd Studio are creative applications built around the public history of SickB Chain, an Arbitrum Orbit AnyTrust L3 on Arbitrum One (chain ID 5016).

The public interface is available at SickB.io. Production source code, detailed composition algorithms, unpublished research and operational implementation materials remain private. This document describes the behavior and boundaries of the released application, not a specification for reproducing its internal composer.

## Architecture at a glance

~~~text
SickB mainnet history
        |
        | read-only public block information
        v
Versioned musical interpretation
        |
        | user creative choices
        v
Browser playback and audio processing
        |
        +--> Listen / rehearse / mix
        +--> Local project and audio downloads
        +--> Optional composition link / Social post
~~~

Herd Radio provides continuous listening. Herd Studio provides bounded composition and recording. They share the application playback environment, allowing someone to discover music on Radio and continue working with it in Studio.

The application introduces no consensus mechanism, financial contract or mandatory blockchain write. It is not a node, validator or replacement for independent chain verification.

## Data and permission boundaries

| Area | Interaction |
| --- | --- |
| Blockchain | Reads publicly available SickB block information, including hashes and relevant public metadata, through the website's existing read service. |
| Composer | Interprets the source range and musical settings into a browser-playable composition. |
| Audio | Synthesizes and mixes generated sound locally in the browser. Recording captures that generated audio, not microphone input. |
| Projects | Keeps local project state and supports user-selected recipe files, downloads and composition links. |
| Social | Uses the existing signed-in Social workflow only when the user chooses to publish. A draft is not a published post. |
| Wallets and assets | Listening and creation require no wallet, gas, token approval, asset transfer, bridge, DEX or Vault interaction. |

The blockchain data and the composition are distinct. Editing music does not edit the source history. A network read request is not an onchain transaction.

This is a feature-level description, not a site-wide privacy or security audit. Normal web and read-service requests may be logged under existing service practices. Optional Social interactions are subject to the application's separate authentication and data handling.

## The common thread across composers

The evolution of Herd Radio is an evolution in interpretation, not a migration away from blockchain data.

| Interpretation | Relationship to the historical source |
| --- | --- |
| Classic (released) | Block fingerprints provide reproducible variation within a musical composition. Public transaction counts also inform the interpretation when available. |
| Chain Score 1 (released) | Retains the source range and fingerprint-based musical foundation while also interpreting public transaction activity, timing and relationships between blocks to develop a composition across the range. |
| Further composers and styles (development) | Explore richer musical forms, instrument expression and creative control while retaining a meaningful relationship to the source history. Individual capabilities are subject to release validation. |

A block fingerprint is not itself a musical score, nor does it directly explain what happened in a block. The software supplies the musical interpretation. The later composer can use additional historical context; that does not make its arrangement the uniquely correct sound of the blockchain.

The architectural goal is to retain three distinguishable contributions: the historical source, the machine's versioned interpretation and the human's creative decisions. Users may override musical choices without changing the source blocks. The same range can therefore support distinct renditions. Preserving the composer and settings is necessary for reproducing an earlier rendition as musical capabilities evolve.

These are conceptual boundaries, not a disclosure of proprietary mapping, weighting or synthesis rules.

## Reproducibility and identity

The design distinguishes the historical source, the versioned musical interpretation and the listener's creative settings.

Classic and Chain Score 1 are different composers, retained so existing projects can continue to open with the intended interpretation. A compatible project file or composition link carries the information needed to recreate that rendition, subject to the availability and consistency of the source blocks and the corresponding composer.

Reproduction of musical events is not a promise of byte-identical audio across browsers, devices or audio formats. A recipe is not an authenticated proof of canonical history, a copyright certificate or an onchain commitment. A recorded performance can differ from a recipe because of live control changes.

A composer unsupported by a particular interface must not be silently substituted for another. For example, Radio does not open Chain Score 1 projects as Classic.

## Engineering scope and evidence

The December 2026 released Studio supports the original and developed composers, a fixed 4–16 block range, timeline navigation, mixing, local project files, audio export and recording, and optional composition sharing.

Development included focused compatibility tests, browser playback and recording tests, and native build validation at earlier release checkpoints. Real mainnet block reads were exercised in the Studio. The founder also reports creating and sharing a composition on SickB Social.

Subsequent interface refinements received author testing and founder approval; the final changes were not all independently or natively validated before merge. Physical devices, Safari and Firefox, broader Social testing and subjective musical evaluation remain areas for further work. This record is not an independent audit or a claim of universal device compatibility.

The production implementation and private development records preserve exact revision identities, tests and research handoffs. Public technical documentation deliberately omits the detailed musical mapping rules, synthesis design, source code, unpublished experiments and deployment internals.

## What makes this direction interesting

The broader idea of translating data into sound is not new. SickB is exploring the combination of public Orbit chain history, reproducible musical interpretation, human creative control, browser-based production and community sharing in a single experience.

The project does not claim to be the first blockchain music system, the first Orbit chain to explore this idea, or the owner of the general concept. No patent, registered intellectual property or exclusive rights are asserted by this document.

## Why this matters to the Orbit ecosystem

SickB is exploring what can be built when an application treats an Orbit chain as more than a financial transaction venue. The same chain that supports asset movement, smart contracts and community infrastructure also provides the public historical material for a creative application.

Herd Studio is an example of lowering the entry barrier: a person can explore, listen, make something and share a rendition before choosing whether to participate in other parts of the ecosystem. It demonstrates a read-oriented use of blockchain history rather than requiring transactions for every interaction. This is creative participation, not a claim of additional transaction volume, consensus participation or measured user adoption.

The broader SickB objective is to reduce friction between people and blockchain technology through practical experimentation. Arbitrum Orbit supplies the foundation on which these experiments can be built. The project welcomes technical feedback and mentorship from the Arbitrum ecosystem as it develops these capabilities, tests its assumptions and learns from other builders.

Additional composers, expressive instruments, deeper editing and optional onchain composition commitments remain development directions rather than released capabilities.

For public chain access and independent read-only verification, see [developer onboarding](developer-start.md).
