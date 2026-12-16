# Parent-chain batch-posting interruption and recovery

**December 2 activity snapshot · Updated December 16, 2026**

The [recovery report](../docs/batch-posting-recovery-2026-11-09.md) explains the rehearsal and repair. The [December 16 publication reference](batch-publication-2026-12-16.md) documents the exact boundaries, certificate signers, historical timing settings and reproducible checks. This page preserves the explorer screenshot and its cost context.

## What happened

SickB continued producing blocks while parent-chain publication stalled. [Batch #1510](https://arbiscan.io/tx/0x305044fea03ba5690468ccafdfed9ddd9d8aed0902da64b09510cd54f3586f9e) landed on Arbitrum One on September 14 at 18:41:59 UTC. [Batch #1511](https://arbiscan.io/tx/0x87c146c0a0a02c781072b4050fca8c47299ed442a0e5069d143976165eb46261) followed on November 9 at 02:50:38 UTC. The gap between successful deliveries was **55 days, 8 hours, 8 minutes and 39 seconds**.

The [December 7 founder journal](../founder-journal/2026-12-07-even-when-nobody-is-watching.md) credits BuffaBull with flagging the issue. The operator widened the inbox timing bounds so the aged backlog could be posted. The first interruption remains unexplained. All 16 catch-up deliveries carried AnyTrust certificates.

Community record #62714 is dated November 8. The owner transaction and recovery receipts establish November 9 UTC as the onchain date. The exact time and time zone of the archived announcement remain unverified.

## Public Arbitrum One references

| Reference | Chain | Identifier |
| --- | --- | --- |
| SickB batch-poster address (founder identified) | Arbitrum One, 42161 | [0x43918b1428BF251BDE138C0FB1Fc470982d1d50d](https://arbiscan.io/address/0x43918b1428BF251BDE138C0FB1Fc470982d1d50d) |
| SickB parent-chain SequencerInbox (project record) | Arbitrum One, 42161 | [0x7d3a5b12568dd638e339fadf38374bb67916ee41](https://arbiscan.io/address/0x7d3a5b12568dd638e339fadf38374bb67916ee41) |
| Public receipt follow-up | Arbitrum One, 42161 | [December 16 publication ledger](data/arb-one-publications-2026-12-16.csv) |
| Source of founder incident report | Original community archive | November 8, 2026, message #62714 |

The founder supplied an **Arbiscan Analytics screenshot dated December 2, 2026** showing this poster address. The following is a **point-in-time screenshot transcription**, not a fresh independent explorer query.

| Screenshot metric | Reported value |
| --- | ---: |
| Transactions from this address | 2,092 |
| Transactions attributed to primary contract interaction | 2,091 |
| Aggregate gas spent for displayed dApp activity | 0.015928741 ETH |
| USD value displayed for that gas figure | $26.41 |
| Days with activity | 108 |
| Longest activity streak | 55 days |
| Address activity start displayed | June 2, 2026 |

The **55-day longest activity streak** counts consecutive active days. The [publication gap](batch-publication-2026-12-16.md#mainnet-recovery) comes from two consecutive inbox deliveries. Their similar durations are coincidental.

The screenshot's **$26.41 is a displayed ETH-to-USD valuation at the screenshot's exchange rate**, not a ledger of historical dollar expenditure, a count of all chain settlement costs, or the cost of operating SickB Chain.

## Why the cost numbers matter

SickB operates its own Ethereum execution and consensus clients, an Arbitrum One Nitro node, SickB L3 sequencing and AnyTrust services, along with supporting infrastructure. Founder-run nodes and public-facing RPC services reduce dependence on purchasing every upstream RPC request from an external provider. They do **not** make infrastructure free.

The parent-chain posting fees visible in Arbiscan are relatively small in the supplied snapshot. In contrast, the founder reports that **rented servers for node and operational infrastructure are a major ongoing expense**. A complete operating-cost breakdown would require server invoices, hardware/storage/bandwidth costs, monitoring, ETH costs on the actual transaction dates and costs on other chains. Neither the screenshot nor the reported gas value is a complete chain cost statement.

The distinguishing engineering claim is **independent design, integration, operation, incident response and recovery of real infrastructure**, rather than a claim that an Orbit deployment is free to run or that its parent-chain safety assumptions disappear.

## Read-only verification plan

A reviewer can reproduce the parent-chain record without accessing SickB's private servers or sending a transaction.

1. On [Arbiscan](https://arbiscan.io/address/0x43918b1428BF251BDE138C0FB1Fc470982d1d50d), list outgoing transactions from the founder-identified batch-poster address on **Arbitrum One, chain 42161**.
2. Restrict posting receipts to calls to the recorded [SequencerInbox](https://arbiscan.io/address/0x7d3a5b12568dd638e339fadf38374bb67916ee41). Do not count wallet funding or unrelated transfers as posted batches.
3. Record the latest successful batch before interruption and the first successful batch after posting was restored. Capture **full transaction hash, UTC timestamp, block number and hash, receipt status, method and decoded batch metadata**.
4. Check the series of transactions during catch-up, including batch sequence or range markers and any relevant `SequencerBatchDelivered` events supported by the deployed contract interface. Confirm ordering and continuity; high transaction volume by itself is not proof that the entire backlog was recovered.
5. Compare parent-chain published ranges against the L3's corresponding derivation/batch progress, using a stated cutoff and accounting for any empty or repeated transactions.
6. Capture a later set of successful posting transactions to document resumed operation. Separately document whether monitoring was improved and how a recurrence would be detected; do not assume alerting was installed.
7. Compute posting gas paid using transaction receipts over an **explicit start/end block range**. If converting to historical USD, use an identified price source and contemporaneous rates rather than today's ETH price.

A useful machine-readable result would contain `parent_chain_id`, `poster_address`, `inbox_address`, `tx_hash`, `block_number`, `block_hash`, `timestamp_utc`, `status`, `gas_used`, `effective_gas_price_wei`, `decoded_batch_sequence` (if available), and `verification_status`.

## Evidence still needed

The [December 16 checks](batch-publication-2026-12-16.md#reproduce-the-checks) cover the pre-gap and post-gap receipts, clock times, count boundaries and inbox settings. To establish why posting first stopped, obtain dated, sanitized runtime evidence. To assess recovery assurance, compare the full historical state and document alert delivery. Any overall operating-cost comparison also needs dated hosting, infrastructure and chain fee records.

Related material: [SickB architecture](../docs/architecture-products.md), [developer review guide](../docs/independent-review.md), [engineering evidence index](INDEX.md), and [outstanding evidence backlog](verification-gaps.md).
