# Recovery batch-delivery events #1511 to #1526

**Operator-run local RPC observation: December 2, 2026.**

This document indexes exactly 16 `SequencerBatchDelivered`-topic log entries supplied from a **read-only query against the founder-operated Arbitrum One Nitro node on H#2**, listening on `http://127.0.0.1:8547`. The operator also checked `eth_chainId`, which returned chain ID **42161**.

**Evidence class:** founder-executed local RPC query with exact public transaction and parent-chain block references. It is reproducible against Arbitrum One RPC nodes; the assistant did not independently execute the query against H#2. The founder subsequently supplied the result of an individual receipt query for every indexed batch. The full raw `eth_getLogs` JSON response has not yet been archived in this repository.

This evidence strengthens the [November 9 recovery engineering report](../docs/batch-posting-recovery-2026-11-09.md). It is not yet proof of the full 195,860-message recovery, continuous L3 derivation, historical block preservation or finalization.

## Query provenance

| Property | Value |
| --- | --- |
| Parent chain | Arbitrum One, chain ID 42161 |
| Query source | Founder-operated Nitro node on H#2, loopback RPC port 8547 |
| SequencerInbox | `0x7d3a5b12568dd638e339fadf38374bb67916ee41` |
| Event signature topic | `0x7394f4a19a13c7b92b5bb71033245305946ef78452f7b4986ac1390b5df4ebd7` |
| Indexed event topic position | `topics[1]`: batch sequence number |
| Start block | `0x1f256b72` (owner recovery transaction block) |
| End block | `0x1f259282` |
| Included batches | 1511 to 1526 inclusive |
| Matching event entries | **16** |
| Sequence continuity within matched event set | **16 distinct consecutive batch numbers; no missing number** |

Exact query reproduced from the operator session:

```bash
RPC=http://127.0.0.1:8547
cast rpc eth_getLogs \
'{
  "fromBlock": "0x1f256b72",
  "toBlock": "0x1f259282",
  "address": "0x7d3a5b12568dd638e339fadf38374bb67916ee41",
  "topics": [
    "0x7394f4a19a13c7b92b5bb71033245305946ef78452f7b4986ac1390b5df4ebd7"
  ]
}' --rpc-url "$RPC" |
  jq -r '
    .[]
    | select(.topics[1][-4:] >= "05e7"
         and .topics[1][-4:] <= "05f6")
    | [.topics[1][-4:], .blockNumber, .transactionHash]
    | @tsv'
```

The filter selects the 16 observed hexadecimal batch sequence numbers `0x05e7` through `0x05f6`. This example preserves the same observed output format, where sequence numbers and blocks are displayed in hex.

## Batch event ledger

| Batch | Arbitrum One block (decimal) | Block (hex) | Batch transaction |
| ---: | ---: | --- | --- |
| 1511 | 522548907 | `0x1f2576ab` | [`0x87c146c0a0a02c781072b4050fca8c47299ed442a0e5069d143976165eb46261`](https://arbiscan.io/tx/0x87c146c0a0a02c781072b4050fca8c47299ed442a0e5069d143976165eb46261) |
| 1512 | 522549016 | `0x1f257718` | [`0x21b24f7778df55bec0e1897a45725bcb144f2a9ceb6eb45497fa33c130289088`](https://arbiscan.io/tx/0x21b24f7778df55bec0e1897a45725bcb144f2a9ceb6eb45497fa33c130289088) |
| 1513 | 522549126 | `0x1f257786` | [`0xdf238600d0d86d717a4011f8991fb2533884981f7d0cd1646b805a43ceee09b7`](https://arbiscan.io/tx/0xdf238600d0d86d717a4011f8991fb2533884981f7d0cd1646b805a43ceee09b7) |
| 1514 | 522549230 | `0x1f2577ee` | [`0xc1b6e9e85b84d32b216e09dd0114c7a804fb72979fea79b5823c254189f53544`](https://arbiscan.io/tx/0xc1b6e9e85b84d32b216e09dd0114c7a804fb72979fea79b5823c254189f53544) |
| 1515 | 522549342 | `0x1f25785e` | [`0x06e4da4de3720ca69cd1b562ffa044e138c4acf77b6930f4c7c5f17f5bc32e84`](https://arbiscan.io/tx/0x06e4da4de3720ca69cd1b562ffa044e138c4acf77b6930f4c7c5f17f5bc32e84) |
| 1516 | 522549464 | `0x1f2578d8` | [`0x352004b2a3a6dcd12b4a3e2e5347330deeb409d1197c0c10fbefa42b9b02de45`](https://arbiscan.io/tx/0x352004b2a3a6dcd12b4a3e2e5347330deeb409d1197c0c10fbefa42b9b02de45) |
| 1517 | 522549571 | `0x1f257943` | [`0xa4afc7c866280b55695aeb35b5c38fcbb1334f7a35b7e7b3f1b0c68296c0a570`](https://arbiscan.io/tx/0xa4afc7c866280b55695aeb35b5c38fcbb1334f7a35b7e7b3f1b0c68296c0a570) |
| 1518 | 522549678 | `0x1f2579ae` | [`0xa441b8388ff32bdf0c35ace3753572f406310796d330c0ef34e43e7bcdb11659`](https://arbiscan.io/tx/0xa441b8388ff32bdf0c35ace3753572f406310796d330c0ef34e43e7bcdb11659) |
| 1519 | 522549782 | `0x1f257a16` | [`0x8657aac6e8932ed46bb52f5c54679826a5d45d82433c6a3001edcc380d7d7e98`](https://arbiscan.io/tx/0x8657aac6e8932ed46bb52f5c54679826a5d45d82433c6a3001edcc380d7d7e98) |
| 1520 | 522549883 | `0x1f257a7b` | [`0x1b2e29a813219a7afe128226440eab9842a5fa55de7ca8e6b42035f0782cafea`](https://arbiscan.io/tx/0x1b2e29a813219a7afe128226440eab9842a5fa55de7ca8e6b42035f0782cafea) |
| 1521 | 522549991 | `0x1f257ae7` | [`0x6d6a0a77eabad32f88977e4534a487bd20a49e09c482aec82a2e57deb0fb5d67`](https://arbiscan.io/tx/0x6d6a0a77eabad32f88977e4534a487bd20a49e09c482aec82a2e57deb0fb5d67) |
| 1522 | 522550097 | `0x1f257b51` | [`0x31428d55943ea95dc38214f92b6d477958d9b469fe3600fd75f828108c1af1d4`](https://arbiscan.io/tx/0x31428d55943ea95dc38214f92b6d477958d9b469fe3600fd75f828108c1af1d4) |
| 1523 | 522550204 | `0x1f257bbc` | [`0x9f0f017365db39c8fd885bbe6657cb9ac59f8258c0da6f5fb0ff86d0a60e10f7`](https://arbiscan.io/tx/0x9f0f017365db39c8fd885bbe6657cb9ac59f8258c0da6f5fb0ff86d0a60e10f7) |
| 1524 | 522550328 | `0x1f257c38` | [`0x67de4b03dadbdde839e3bf8de04eb708764d623d47bba79ce859c804f12f4f3e`](https://arbiscan.io/tx/0x67de4b03dadbdde839e3bf8de04eb708764d623d47bba79ce859c804f12f4f3e) |
| 1525 | 522550437 | `0x1f257ca5` | [`0x26817d9c74fe64ad199dc3c50245fdbfb2fe73dc7dff117fd7693cad50d386be`](https://arbiscan.io/tx/0x26817d9c74fe64ad199dc3c50245fdbfb2fe73dc7dff117fd7693cad50d386be) |
| 1526 | 522550529 | `0x1f257d01` | [`0xbfd9c431568db7e739c1d74c762d1171b0ed3342a74c6fbdcb53040d7e6822e1`](https://arbiscan.io/tx/0xbfd9c431568db7e739c1d74c762d1171b0ed3342a74c6fbdcb53040d7e6822e1) |

**Checked from the supplied log output:** exactly 16 entries, 16 unique transaction hashes, every integer batch number from **1511 to 1526** present once, and increasing parent-chain block numbers.

The subsequent **16 receipt checks** confirm transaction status and gas charges for each of these event references, as detailed below. Sender/recipient, timestamps, complete event data, historical block hashes and published message boundaries are still separate validation tasks.

## Receipt status and gas-cost confirmation

**December 2 follow-up: the founder executed `eth_getTransactionReceipt` for each of the 16 hashes above against the same H#2 Arbitrum One RPC.** The supplied command output contains one row per batch. All returned status `0x1` and each receipt contained exactly one matching `SequencerBatchDelivered` event emitted by the configured SequencerInbox.

| Batch | Receipt status | Gas used (hex) | Effective gas price (wei) | Matching batch logs | Fee (wei) |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1511 | `0x1` | 107575 | 70006000 | 1 | 7530895450000 |
| 1512 | `0x1` | 107599 | 70004000 | 1 | 7532360396000 |
| 1513 | `0x1` | 107599 | 70134000 | 1 | 7546348266000 |
| 1514 | `0x1` | 107599 | 70118000 | 1 | 7544626682000 |
| 1515 | `0x1` | 107599 | 70014000 | 1 | 7533436386000 |
| 1516 | `0x1` | 107599 | 70000000 | 1 | 7531930000000 |
| 1517 | `0x1` | 107599 | 70000000 | 1 | 7531930000000 |
| 1518 | `0x1` | 107599 | 70026000 | 1 | 7534727574000 |
| 1519 | `0x1` | 107599 | 70000000 | 1 | 7531930000000 |
| 1520 | `0x1` | 107599 | 70068000 | 1 | 7539246732000 |
| 1521 | `0x1` | 107599 | 70414000 | 1 | 7576475986000 |
| 1522 | `0x1` | 107599 | 70114000 | 1 | 7544196286000 |
| 1523 | `0x1` | 107599 | 70040000 | 1 | 7536233960000 |
| 1524 | `0x1` | 107599 | 70016000 | 1 | 7533651584000 |
| 1525 | `0x1` | 107599 | 70034000 | 1 | 7535588366000 |
| 1526 | `0x1` | 107599 | 70000000 | 1 | 7531930000000 |
| **Total** | **16 success** | **1721560** | | **16** | **120615507668000** |

The gas-price values were converted from the returned hexadecimal `effectiveGasPrice` fields. Fees use integer arithmetic, `gasUsed * effectiveGasPrice`, on **each receipt** before summing:

- **Total transaction gas used:** 1,721,560.
- **Total fees paid by these 16 Arbitrum One transactions:** **0.000120615507668 ETH**, or **120,615,507,668,000 wei**.
- **Average per recovery posting:** **0.00000753846922925 ETH**.
- The source output confirms matching event count but does **not** include the complete raw receipt object or its other logs. Block hashes, UTC block timestamps and exact batch message boundaries remain separate checks.

These are the transaction fees reported by Arbitrum One for the **16 identified posting transactions**, not a historical USD accounting figure, a full validator/AnyTrust cost statement, or the cost of SickB's self-operated Nitro, Reth, Lighthouse and hosting infrastructure. The successful receipts establish successful transactions and matching batch events, but do not independently prove the operator-reported total of **195,860 historical messages** or finalized L3 history.

## Recovery accumulator continuity

**December 2 follow-up:** the founder made a separate read-only `eth_getLogs` query against H#2 and compared the three indexed topics of every `SequencerBatchDelivered` event for batches #1511 through #1526. The deployed event schema identifies `topics[1]` as `batchSequenceNumber`, `topics[2]` as `beforeAcc`, and `topics[3]` as `afterAcc`.

The operator-supplied result was:

```json
{
  "events": 16,
  "linksChecked": 15,
  "mismatches": [],
  "firstBeforeAcc": "0xfcb11a13fb05ac45b7dec7b90af034d9ddaceaee7ffce0e5afebb0e51d5b3a94",
  "lastAfterAcc": "0x0ca7409df44801b63a678a785cca67107e9d52b7a27b5cf3070c66113c965f49"
}
```

For each adjacent pair in the ordered recovery sequence, the operator checked:

```text
batch[i].afterAcc == batch[i + 1].beforeAcc
```

All **15 comparisons matched**; the output contains no mismatches. This is stronger than sequence-number continuity alone: the **16 recovery batch events form one uninterrupted accumulator chain** according to the founder's read-only query output. No write operations were required.

**Limitations:** this comparison covers only internal recovered-batch links. A separate boundary check below now confirms the first `beforeAcc` against the stored `inboxAccs(1510)`. The combined checks do not decode message ranges, reconstruct the reported 195,860 messages, prove historical L3 block-hash preservation, or confirm derivation/finalization on chain 5016. Public independent repeat execution is welcome.

## Boundary verification: #1510 to #1511

**December 2 follow-up, read-only on founder-operated H#2 Nitro RPC.** The founder queried the deployed SequencerInbox's stored accumulator at index **1510**:

```bash
cast call \
  0x7d3a5b12568dd638e339fadf38374bb67916ee41 \
  "inboxAccs(uint256)(bytes32)" 1510 \
  --rpc-url http://127.0.0.1:8547
```

The returned value was:

```text
0xfcb11a13fb05ac45b7dec7b90af034d9ddaceaee7ffce0e5afebb0e51d5b3a94
```

That is an **exact 32-byte match** with the indexed `beforeAcc` of recovered batch **#1511**, recorded above:

```text
inboxAccs(1510) == batch1511.beforeAcc
```

Together with the **15 of 15** adjacent recovered-batch accumulator comparisons, the supplied read-only results establish **16 matching accumulator links across the #1510 to #1526 boundary and recovered sequence**. The historic #1510 transaction, its inclusion date and receipt are still to be independently indexed. This check does not decode message counts or verify downstream L3 finalization.

## Ending accumulator stored-state verification

**December 2 follow-up, read-only against H#2's Arbitrum One Nitro RPC.** The founder called:

```bash
cast call \
  0x7d3a5b12568dd638e339fadf38374bb67916ee41 \
  "inboxAccs(uint256)(bytes32)" 1526 \
  --rpc-url http://127.0.0.1:8547
```

The contract returned:

```text
0x0ca7409df44801b63a678a785cca67107e9d52b7a27b5cf3070c66113c965f49
```

This **exactly matches batch #1526's `afterAcc`**, obtained earlier from its `SequencerBatchDelivered` event. With the already matched `inboxAccs(1510)` boundary and the 15 adjacent recovered-batch accumulator comparisons, the supplied operator observations show:

| Accumulator check | Matching results |
| --- | --- |
| Stored batch #1510 accumulator to batch #1511 `beforeAcc` | 1 of 1 |
| Between recovered batch events #1511 through #1526 | 15 of 15 |
| Final batch #1526 `afterAcc` to `inboxAccs(1526)` | 1 of 1 |
| **Total accumulator equality checks** | **17 of 17** |

The results support consistent **stored endpoints and internal event accumulator linkage**, not independent reconstruction of every batch's message payload, count or L3 derivation. The calls were executed by the founder and their outputs supplied for documentation.

## UpgradeExecutor recovery receipt, separately observed

The founder also independently queried historical block **522,546,034** through the same H#2 Nitro RPC node, retrieving block hash `0x90846c3c8d9cdd99bbe0bee9cef4c98d2532e8ef7ac5c6332e0507ac0df66451`, timestamp **November 9, 2026, 02:37:23 UTC**, and identified this owner transaction:

- Transaction: [`0x27b13a8030c9d67dc3c70fdaf8640d5feb654e59d6156f0420916a7c0844ea8c`](https://arbiscan.io/tx/0x27b13a8030c9d67dc3c70fdaf8640d5feb654e59d6156f0420916a7c0844ea8c)
- Sender: `0xc537f5856084ffbb1447059f84efd7d6102e1918`
- Target: UpgradeExecutor at `0x891e283312d2b9cfd5a41384d737652a40b1fb85`
- Receipt: `status=0x1`, `gasUsed=0x118ab` (**71,851 gas**), three logs.
- Calldata: outer selector `0xbca8c7b5` targeting SequencerInbox at `0x7d3a5b12568dd638e339fadf38374bb67916ee41`; inner selector `0xb31761f8` with four encoded values `[648000,300,7776000,3600]`.
- The first SequencerInbox log in that receipt contains those four new values as 32-byte words.

The success receipt and data match the recorded temporary recovery configuration. **The transaction did not independently demonstrate that the old values were `[28800,300,345600,3600]`**, that the values were later restored, or that any monitoring was deployed. Historical state and subsequent receipts remain separate checks.

## Next verification pass

1. **Completed:** the founder queried all 16 individual receipts. Each has `status=0x1` and one matching SequencerInbox batch event. **Remaining:** preserve complete raw receipts, transaction calldata and senders, canonical block hashes, block timestamps and decoded batch event metadata.
2. Query the corresponding blocks to attach **UTC timestamps** and confirm their canonical block hashes.
3. **Completed:** the two stored accumulator endpoints and all 15 internal recovered-batch links match their corresponding event values (17 of 17 equality checks). **Still required:** decode the recovered batches' complete message ranges, accounting for delayed messages and the deployed SequencerInbox ABI. Accumulator continuity alone does not prove full message coverage.
4. Independently check batch **#1510** before the interruption and derivation/finalization results after batch **#1526** on the SickB L3.
5. Retrieve and publish safe original and restored contract-state reads, plus sanitized historical block-hash test results, if available.

Related: [engineering evidence index](INDEX.md), [incident activity and cost snapshot](parent-chain-batch-posting-incident-2026.md), [remaining verification gaps](verification-gaps.md).

**Status: the [supplied raw-archive reconciliation](arb-one-recovery-archive-reconciliation-2026-12-02.md) now checks all 16 complete transactions/receipts/blocks, their UTC timestamps and 15 continuous declared message-count boundaries. The calldata delta is 195,861, correcting the earlier 195,860 historical report by one. Remaining tasks include external second-source confirmation, the original #1510 receipt and complete L3 derivation/finalization.**
