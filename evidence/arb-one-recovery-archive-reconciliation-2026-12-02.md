# November 9 parent-chain batch recovery: raw-archive reconciliation

**Archive review date: December 2, 2026. Evidence class: operator-supplied full JSON-RPC data, independently checked for internal consistency.**

The founder copied a read-only recovery evidence archive from the self-operated H#2 Arbitrum One Nitro RPC node. This report is a deterministic review of those supplied files. It does not claim that a second node was queried by the reviewer, that every historical L3 block was rederived, or that the 55-day outage root cause is fully understood.

**December 16 follow-up.** A separate [public RPC review](batch-publication-2026-12-16.md) matched the owner transaction and all 16 postings to this archive's published results. It added the #1510 receipt, #1527 continuation, committee signatures and historical timing reads. The sections below describe the original December 2 data.

## Exact source and scope

- Source filename: `sickb-recovery-evidence.tar.gz`
- **SHA-256 of the supplied archive:** `d8981045eadbba4520eecef947e32a77a925af6d31eca7a2528c6fadb84e1d7c`
- Parent RPC chain ID recorded: `0xa4b1` = **42161** (Arbitrum One)
- Archived artifacts: 16 batch transactions, 16 receipts, 16 parent blocks, all 16 selected batch events, owner UpgradeExecutor transaction/receipt/block, both stored accumulator outputs, and one SickB L3 historical block.
- [Machine-readable 16-row count ledger](data/arb-one-recovery-message-counts-2026-12-02.csv)
- [Full transaction-hash and accumulator evidence index](arb-one-recovery-batch-events-2026-12-02.md)

The raw archive was uploaded for review but is **not yet stored in the public GitHub repository**. Its SHA-256 identifies the precise input so that anyone holding the same archive can compare the results. The CSV and public transaction links can be independently checked using an Arbitrum One RPC or Arbiscan.

## Receipt and block consistency

The following checks passed across **all 16** recovery batch numbers **#1511 through #1526**:

1. Each `eth_getTransactionByHash` transaction's hash matched its receipt and its corresponding `SequencerBatchDelivered` log.
2. Each transaction and receipt's parent-chain block number and block hash matched the separately retrieved block.
3. Each transaction was from batch poster `0x43918b1428bf251bde138c0fb1fc470982d1d50d` to SequencerInbox `0x7d3a5b12568dd638e339fadf38374bb67916ee41` on chain **42161**.
4. Each receipt had `status=0x1` and one matching sequencer batch-delivery event. The returned event's topics and data matched the independently retrieved event list.
5. Batch numbers and parent-chain block order were strictly increasing.

Previously recorded checks also matched all **15 internal accumulator links** and the stored `inboxAccs(1510)` and `inboxAccs(1526)` endpoints: **17 of 17 exact accumulator comparisons**.

## Decoded message-count boundaries

All 16 recovery transactions used selector `0x8f111f3c`, corresponding to:

```solidity
addSequencerL2BatchFromOrigin(
    uint256 sequenceNumber,
    bytes data,
    uint256 afterDelayedMessagesRead,
    address gasRefunder,
    uint256 prevMessageCount,
    uint256 newMessageCount
)
```

Decoding the full transaction calldata establishes the following:

| Check | Archive-derived result |
| --- | ---: |
| First `prevMessageCount`, batch #1511 | **111,118** |
| Final `newMessageCount`, batch #1526 | **306,979** |
| Sum of all 16 `newMessageCount - prevMessageCount` values | **195,861** |
| Adjacent message-count boundaries matching | **15 of 15** |
| Delayed messages previously read (`afterDelayedMessagesRead`) | 10 for each of 16 calls |
| First recovered inclusion, Arbitrum One | **November 9, 2026, 02:50:38 UTC** |
| Final recovered inclusion, Arbitrum One | **November 9, 2026, 02:58:08 UTC** |
| Elapsed parent-chain posting window | **7 minutes, 30 seconds** |

The full [CSV ledger](data/arb-one-recovery-message-counts-2026-12-02.csv) gives each batch's hash, Arbitrum One block, inclusion timestamp, previous count, new count, and delta. The `prevMessageCount` of each next batch equals the prior `newMessageCount` throughout.

**Count correction.** The November 9 account originally gave 195,860 messages ending at index 306,977. The successful calls declare indices 111,118 through 306,978 inclusive, for **195,861** messages. The one-message difference came from the earlier count. All 16 calls succeeded.

The count values are decoded from the **successfully included batch-posting calls**. Together with the accumulator links, they strongly support continuous recovery publication. Fully proving execution derivation for each L3 message, the historical block hashes, and finality remains a separate task.

## Recovery transaction and parent-chain fees

The same archive includes the successful owner transaction:

- UpgradeExecutor tx: [`0x27b13a8030c9d67dc3c70fdaf8640d5feb654e59d6156f0420916a7c0844ea8c`](https://arbiscan.io/tx/0x27b13a8030c9d67dc3c70fdaf8640d5feb654e59d6156f0420916a7c0844ea8c)
- Arbitrum One block **522,546,034**, included **November 9, 2026, 02:37:23 UTC**.
- Receipt status `0x1`. The calldata targets the SequencerInbox with the four recovery values `[648000, 300, 7776000, 3600]`.

Fees were calculated for each receipt as `gasUsed * effectiveGasPrice`, using integer wei values before summing:

| Defined set | Gas used | Fees |
| --- | ---: | ---: |
| 16 successful posting transactions | 1,721,560 | **0.000120615507668 ETH** |
| 1 successful owner configuration transaction | 71,851 | **0.000001438025985851 ETH** |
| **These 17 transactions only** | **1,793,411** | **0.000122053533653851 ETH** |

These are **Arbitrum One transaction fees**, not total recovery expenditure or the full cost of running self-operated Ethereum, Arbitrum One, SickB sequencer and AnyTrust nodes.

## Separate SickB L3 historical reference

The archive also contains a read-only SickB L3 block response for **block 306,978**:

- Hash `0xc14759cc06f2cc0c0d98073f4b0f9dd651e570fd1b38ab12060afd1d04ab24da`
- Block timestamp: **November 9, 2026, 02:57:37 UTC**
- One observed L3 block is **not** a complete historical hash-comparison result, finality proof, or fully reproduced message derivation.

## Remaining evidence requirements

The [publication ledger](data/arb-one-publications-2026-12-16.csv) includes batch #1510 and the full recovery range. The [contract readings](data/arb-one-timing-2026-12-16.csv) show the original bounds and the expanded values through the December 16 sample. A return to the previous settings has not been established.

The [December 3 reconstruction](../docs/independent-mainnet-reconstruction-2026-12-03.md) reproduced the block 306,978 hash on a separate founder-operated machine. The full historical comparison, original stoppage, settlement and alerting remain separate [verification tasks](verification-gaps.md). The time zone of the November 8 announcement is still unconfirmed.

Related material includes the [November 9 incident report](../docs/batch-posting-recovery-2026-11-09.md), [December 16 reference](batch-publication-2026-12-16.md) and [evidence index](INDEX.md).
