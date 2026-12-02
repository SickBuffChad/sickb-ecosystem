# Parent-chain batch-posting interruption and recovery

**Incident recorded by the founder; evidence inventory updated December 2, 2026.**

This record focuses on the founder-identified Arbitrum One posting address, the December 2 explorer activity/cost snapshot and the public receipt-verification path. The detailed [November 9 recovery engineering report](../docs/batch-posting-recovery-2026-11-09.md) now documents the operator-reported rehearsal, timing-bound change and production catch-up.

## What happened

During 2026, SickB's batch poster **stopped submitting batches to its Arbitrum One parent chain for approximately 55 days**. The interruption was **not detected at the time**. Joshua Spoehr subsequently identified the problem, repaired the posting process, submitted the accumulated backlog and restored posting.

An archived founder announcement dated **November 8, 2026** reports that the entire 55-day backlog had been recovered (community record #62714). That is a contemporaneous founder report, not an independently indexed batch-by-batch proof package.

The incident concerns **parent-chain batch publication**. It must not be described simply as 55 days of SickB L3 block-production downtime, nor as an incident with no security or settlement implications. L3 execution, data availability, parent-chain publication and parent-chain finality are distinct states. A complete technical incident report should establish each independently.

The [operator recovery report](../docs/batch-posting-recovery-2026-11-09.md) identifies last published batch **#1510**, first resumed batch **#1511**, a temporary SequencerInbox timing-bound change, and production recovery through **#1526**. Its underlying transaction hashes, original/restored state reads, complete batch continuity, initial root cause and any production monitoring deployment still require public reproduction. Those details cannot be inferred from the Arbiscan activity graph.

## Public Arbitrum One references

| Reference | Chain | Identifier |
| --- | --- | --- |
| SickB batch-poster address (founder identified) | Arbitrum One, 42161 | [0x43918b1428BF251BDE138C0FB1Fc470982d1d50d](https://arbiscan.io/address/0x43918b1428BF251BDE138C0FB1Fc470982d1d50d) |
| SickB parent-chain SequencerInbox (project record) | Arbitrum One, 42161 | [0x7d3a5b12568dd638e339fadf38374bb67916ee41](https://arbiscan.io/address/0x7d3a5b12568dd638e339fadf38374bb67916ee41) |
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

The **55-day longest activity streak shown by Analytics is a consecutive posting-activity statistic**, not the 55-day period when posting was interrupted. Do not cite the streak as proof of the outage duration or of backlog recovery. These require timestamps, transactions, call data and events across the interruption window.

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

- Exact first and last parent-chain transactions bounding the absence of posts.
- Exact UTC dates and duration, computed from canonical Arbitrum One block timestamps.
- Dated recovery transactions with complete batch sequence coverage and L3 derivation confirmation.
- A sanitized account of the actual failed component, repair and recurrence monitoring.
- A separate, dated cost ledger for rented infrastructure and chain-specific gas charges if the project publishes an overall operating-cost comparison.

Until those are independently indexed, the 55-day incident and full-backlog recovery remain founder-reported, supported by the operator's [detailed recovery report](../docs/batch-posting-recovery-2026-11-09.md), the dated project record and an address-level explorer snapshot. This is an evidence collection task, not a request to modify the batch poster or any live chain configuration.

Related material: [SickB architecture](../docs/architecture-products.md), [developer review guide](../docs/independent-review.md), [engineering evidence index](INDEX.md), and [outstanding evidence backlog](verification-gaps.md).
