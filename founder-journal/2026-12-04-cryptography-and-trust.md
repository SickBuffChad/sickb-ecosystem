# When Cryptography Comes Under Attack, Trust Becomes the Most Valuable Commodity

**Artificial intelligence, cybersecurity and the engineering philosophy behind SickB Vault**

*Joshua Spoehr, Founder of SickB Digital LLC | December 4, 2026*

*Founder perspective, developed with AI-assisted research and editing. This is a discussion of security architecture, not an independent security audit.*

Everyone is freaking out because major technology companies are warning that cryptography could be compromised.

Cryptocurrency markets are falling, but consider the implications beyond cryptocurrency. If the cryptographic foundations of modern technology were to fail on a significant scale, digital assets would be among many serious problems facing society.

Banking, national defense, telecommunications, digital identities, healthcare, industrial infrastructure and virtually every trusted digital interaction depend on cryptography.

This is not simply a cryptocurrency problem.

**It is a civilization-wide cybersecurity challenge.**

## The NSA warning

On December 2, 2026, the United States National Security Agency called for an accelerated transition to post-quantum cryptography across national security systems, following disclosures from leading artificial intelligence companies concerning the security of some existing cryptographic systems.

A [joint statement from the NSA, CISA and the Office of the National Cyber Director][joint] clarified that these discoveries do not currently constitute an immediate, widespread threat to the cryptographic systems concerned.

Nevertheless, the direction is clear.

Artificial intelligence is accelerating mathematical research, vulnerability discovery and offensive cybersecurity capabilities. Combined with advancements in quantum computing, the security assumptions upon which modern digital infrastructure was constructed are increasingly being challenged. AI-assisted cryptanalysis and quantum computing are distinct threats; the disclosures do not establish that either has broken Ethereum's signature scheme.

The question is no longer simply whether our cryptography is sufficiently strong today.

It is whether our systems are architecturally prepared to adapt tomorrow.

## Billions stolen without breaking the mathematics

Consider two of the largest cryptocurrency security breaches in history.

**February 21, 2025: Bybit**

Approximately $1.5 billion in digital assets was stolen, according to the [FBI][bybit-fbi]. Bybit's [incident timeline][bybit] describes a compromise involving the Safe wallet signing interface.

**October 29, 2026: Binance**

Approximately $6.36 billion in digital assets was removed across ten blockchains, according to [TRM Labs][trm]. The [FBI][binance-fbi] attributed the attack to North Korean cyber actors, and TRM's assessment points toward compromised hot-wallet signing infrastructure.

Together, these incidents represent nearly $8 billion in gross stolen digital assets, before subsequent freezes or recoveries.

Neither incident required the demonstrated defeat of Ethereum's underlying elliptic curve cryptography.

Instead, attackers compromised the systems surrounding cryptographic authorization.

That distinction is extraordinarily important.

A blockchain can correctly validate a digital signature while having no knowledge of whether the transaction represents the genuine intention of its owner.

**A mathematically valid signature is not necessarily a legitimate human decision.**

## Why I built SickB Vault

In December 2025, I lost a mobile phone containing access to wallets and authentication systems.

That experience forced me to reconsider the relationship between digital ownership, physical devices and financial accessibility.

Why should the device I use every day necessarily hold the authority to control everything I own?

Why should interacting with decentralized finance require repeatedly exposing my primary wallet's signing authority?

Could I separate everyday financial activity from the underlying ownership of the assets?

Those questions helped shape the architecture of SickB Vault.

Today, SickB Vault operates on SickB Chain, a live Arbitrum Orbit AnyTrust Layer 3 parented to Arbitrum One, with Ethereum as the underlying settlement foundation.

The objective is straightforward:

**Introduce an additional, programmable security boundary between digital assets and everyday transaction activity, without transferring ownership to SickB.**

## Security through separation of authority

SickB Vault is not simply another cryptocurrency wallet interface.

It is an architecture built around individually owned smart contracts, cryptographic device authorization and constrained transaction execution.

The system separates several distinct responsibilities.

**Asset ownership**

The original wallet retains ownership authority over its Vault contract. Registering a device does not transfer that ownership to SickB or to the device.

**Device authentication**

Registered passkeys provide a separate cryptographic mechanism for authorizing supported transactions.

Where supported, biometric verification allows a user to authorize an action using a fingerprint or facial recognition without repeatedly interacting with their primary cryptocurrency wallet.

The biometric information is not the blockchain signing key. It is a local mechanism for authorizing the use of a cryptographic credential; device PINs may also satisfy user verification depending on the authenticator.

**Transaction execution**

The Vault executor is designed to process defined operations under smart contract constraints, rather than granting unrestricted transaction authority to an everyday device.

**Operational infrastructure**

Relaying and gas sponsorship facilitate supported transactions. These services have their own defined responsibilities and security boundaries.

**Device control**

Registered devices can be managed by the owner. The human device authorization pathway can also be locked independently of the underlying wallet ownership. That lock does not disable the separate owner or bot pathways.

This is an application of an established cybersecurity principle known as the principle of least privilege.

A device should possess only the authority necessary to perform its intended function.

## Two cryptographic foundations

Traditional Ethereum wallets generally use ECDSA signatures over the secp256k1 elliptic curve.

SickB Vault's device authorization architecture introduces another cryptographic mechanism using P-256, also known as secp256r1, through its passkey implementation.

These are separate cryptographic credentials serving different purposes.

The primary wallet establishes ownership authority.

The registered device authorizes specific supported actions.

The smart contract enforces the rules under which those actions can be executed.

Additional protections in the device authorization design include nonce validation, transaction expiration, origin validation and verification of user presence and user verification.

These mechanisms are intended to reduce replay attacks, unauthorized credential use and the abuse of delegated transaction authority. These implementation details are founder-reported; independent verification against the deployed contracts remains outstanding.

Importantly, this is not a claim that P-256 is quantum resistant or that combining two elliptic curves creates post-quantum security. Nor is this a claim that every Vault transaction requires both signatures.

Both signature schemes remain dependent on mathematical assumptions that future cryptographic advances could challenge.

The architectural advantage is the separation of responsibilities and the possibility of evolving authorization mechanisms through future development and migration, without making every everyday interaction dependent on the primary ownership key.

## Defense in depth

There is no single cybersecurity mechanism that protects against every possible attack.

Passwords can be stolen.

Interfaces can be manipulated.

Devices can be compromised.

Employees can be socially engineered.

Private keys can be exposed.

Smart contracts can contain vulnerabilities.

Cryptographic algorithms themselves can eventually become obsolete.

Effective cybersecurity is therefore not about assuming that any individual component is invulnerable.

It is about designing systems in which the compromise of one component does not automatically grant unrestricted authority over everything else.

SickB Vault applies this philosophy at the application and smart contract level.

Individual Vaults, constrained device authorization, separate ownership credentials and independently managed execution permissions are intended to reduce the scope of particular security failures.

There are still important trust boundaries, including owner wallet security, delegated bot permissions, contract administration, bridge infrastructure, relaying services and the underlying blockchain.

The architecture must be evaluated against each of them. In particular, theft of the owner key may defeat the ownership boundary. Loss of that key can also impair recovery. A compromised interface may misrepresent a transaction even if a passkey verifies correctly. Separate credentials are not a guarantee against a compromise of their shared environment.

The objective is not to eliminate every conceivable risk.

**It is to reduce unnecessary exposure and contain the consequences of a security failure.**

## Preparing for a post-quantum world

The recent [NSA guidance][nsa] emphasizes the need to transition to post-quantum cryptography. A related engineering principle is cryptographic agility.

Cryptographic agility is the ability of a system to adapt its cryptographic mechanisms as existing algorithms become vulnerable or obsolete.

For blockchain developers, this presents a significant engineering challenge.

Immutable smart contracts provide protection against unauthorized modification of their code, but immutability also means that replacing an obsolete cryptographic mechanism may require deploying new contracts and migrating assets.

Future development must consider quantum-resistant authorization, secure credential migration, algorithm diversity and compatibility with evolving Ethereum and Arbitrum infrastructure.

SickB Vault is not currently a post-quantum security solution.

However, separating ownership, authentication and execution provides a meaningful architectural foundation from which future authorization mechanisms can be investigated. A secure migration would need to address both the owner and device signature schemes, as well as the underlying network. No working post-quantum migration is claimed.

Security must be treated as an ongoing engineering discipline, not a feature that can be completed and forgotten.

## Digital trust must be verifiable

On December 3, 2026, SickB completed a documented reconstruction of its published blockchain history from genesis using a separate, non-sequencing Nitro node.

The founder-operated test machine reconstructed the chain through block 366,673 and reproduced an exact historical block hash from the November batch-posting recovery.

This was not an independent third-party security audit. It was a separate-machine reconstruction using parent-chain messages and founder-operated AnyTrust and RPC infrastructure.

Nevertheless, it demonstrates an important engineering philosophy.

Do not simply tell people that something works.

Publish the evidence necessary for others to investigate whether it works.

The SickB ecosystem repository is now documenting its architecture, deployed contracts, transaction evidence, operational history, known limitations and independent review procedures.

I welcome outside engineering scrutiny.

Security claims should be challenged, tested and supported by reproducible evidence.

## Human trust in the age of artificial intelligence

Artificial intelligence is making it increasingly difficult to distinguish genuine human interactions from manufactured ones.

Voices can be replicated.

Faces can be synthesized.

Identities can be impersonated.

Convincing messages can be generated at extraordinary scale.

Even the mathematical systems underpinning digital trust are facing new challenges.

As these capabilities advance, I believe trust will become one of the most valuable commodities in the world.

Not merely financial trust.

Not merely institutional trust.

**Digital trust and human trust.**

Digital trust is established through cryptographic verification, transparent rules, constrained authority and reproducible evidence.

Human trust is established through accountability, integrity, transparency and demonstrated behavior over time.

SickB is being built on both foundations.

I do not want people to trust SickB simply because I tell them to.

I want to build technology that increasingly allows people to verify what I tell them.

There is a fundamental difference.

**The future of digital finance will not be defined solely by who builds the fastest blockchain, the largest exchange or the most sophisticated artificial intelligence.**

It will also be defined by who can build systems worthy of trust when trust itself becomes increasingly difficult to establish.

That is the direction in which I am building SickB.

---

## Technical references and further reading

SickB engineering documentation:

- [Architecture and deployed products](../docs/architecture-products.md)
- [Developer start and chain-qualified contract addresses](../docs/developer-start.md)
- [Independent developer review framework](../docs/independent-review.md)
- [December 3 mainnet reconstruction report](../docs/independent-mainnet-reconstruction-2026-12-03.md)
- [Outstanding verification gaps](../evidence/verification-gaps.md)

External sources:

- [NSA: Immediate transition to post-quantum cryptography, December 2, 2026][nsa]
- [Joint ONCD, NSA and CISA statement, December 2, 2026][joint]
- [FBI: Bybit theft attribution, February 2025][bybit-fbi]
- [Bybit: Security incident timeline][bybit]
- [FBI: Binance theft attribution, October 2026][binance-fbi]
- [TRM Labs: Binance incident analysis, October 30, 2026][trm]

[nsa]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
[joint]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[bybit-fbi]: https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack
[bybit]: https://www.bybit.com/en/learn/this-week-in-bybit/bybit-security-incident-timeline
[binance-fbi]: https://www.fbi.gov/investigate/cyber/alerts/2026/north-korea-responsible-for-6-billion-binance-attack
[trm]: https://www.trmlabs.com/resources/blog/north-korea-steals-usd-6-36-billion-from-binance-in-the-largest-hack-in-history

**SICKB | MAKE YOURSELF HERD.**

[SickB Digital LLC](https://sickb.io) | [Founder Journal](README.md)
