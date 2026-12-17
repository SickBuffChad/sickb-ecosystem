# SickB batch publication and AnyTrust fallback

**Engineering reference · December 16, 2026**

SickB mainnet (5016) on Arbitrum One (42161). The snapshot ends at [parent block 533,981,953](https://arbiscan.io/block/533981953) at 23:12:26 UTC. Times below are UTC.

**The sequencer kept producing SickB blocks during the 55-day gap.** Arbitrum One recorded no new SickB batches between #1510 and #1511. When posting resumed, all 16 recovery batches carried signed AnyTrust certificates. The original reason posting stopped remains open.

[Mainnet batch ledger (CSV)](data/arb-one-publications-2026-12-16.csv) · [Historical timing settings (CSV)](data/arb-one-timing-2026-12-16.csv) · [Recovery report](../docs/batch-posting-recovery-2026-11-09.md)

## How to read the evidence

A sequencer orders transactions and produces blocks. A batch poster publishes that history to the parent chain. Normally SickB's data availability committee signs a commitment to the batch, and the poster submits the certificate to Arbitrum One. A node reading the certificate still needs the corresponding data to replay the batch.

If too few committee members sign, a working poster can publish full batch data on the parent chain when its software and configuration allow it. This changes **what the poster sends**. Fallback still requires a working poster and messages within the inbox timing bounds. Check parent-chain receipts to see which method ran.

## Mainnet recovery

| Arbitrum One record | Time in 2026 | What the receipt shows |
| --- | --- | --- |
| [Batch #1510](https://arbiscan.io/tx/0x305044fea03ba5690468ccafdfed9ddd9d8aed0902da64b09510cd54f3586f9e) | Sep 14, 18:41:59 | Last delivery before the gap. The next message index was 111,118. |
| [Owner transaction](https://arbiscan.io/tx/0x27b13a8030c9d67dc3c70fdaf8640d5feb654e59d6156f0420916a7c0844ea8c) | Nov 9, 02:37:23 | The SequencerInbox timing bounds changed. |
| [Batch #1511](https://arbiscan.io/tx/0x87c146c0a0a02c781072b4050fca8c47299ed442a0e5069d143976165eb46261) | Nov 9, 02:50:38 | Publication resumed at message index 111,118. |
| [Batch #1526](https://arbiscan.io/tx/0xbfd9c431568db7e739c1d74c762d1171b0ed3342a74c6fbdcb53040d7e6822e1) | Nov 9, 02:58:08 | Last recovery batch. The next index was 306,979. |
| [Batch #1527](https://arbiscan.io/tx/0x4cec316473e7c1358e19201862fb41d9a9a6eaf7a9cc7d2fec06df294c18522d) | Nov 9, 03:58:15 | The following batch started at 306,979. |

**55 days, 8 hours, 8 minutes and 39 seconds** elapsed between the two deliveries on either side of the gap. This interval measures successful publications. It cannot date the first failed attempt. For example, [SickB block 190,000](https://sickb.io/explorer/block/190000) has a timestamp of October 10 at 15:04:16. Its [batch #1517](https://arbiscan.io/tx/0xa4afc7c866280b55695aeb35b5c38fcbb1334f7a35b7e7b3f1b0c68296c0a570) reached Arbitrum One on November 9.

The 16 recovery transactions took **7 minutes 30 seconds** from first to last inclusion. Their consecutive count arguments give **306,979 − 111,118 = 195,861 declared messages**. The final included index is 306,978. This corrects the early estimate of 195,860. Sequencer messages and user transactions are different units.

Public RPC reads confirmed the [December 2 archive results](arb-one-recovery-archive-reconciliation-2026-12-02.md) for the owner transaction and all 16 recovery transactions. The [original count ledger](data/arb-one-recovery-message-counts-2026-12-02.csv) agrees on every batch number, block, transaction hash, time and count boundary. The 16 posting fees total **0.000120615507668 ETH**, excluding the owner transaction. Batch #1510 and #1527 were checked separately.

## Timing settings

The operator widened the SequencerInbox window so Nitro could post the aged messages. The configured delay increased from four to **90 days**. The expanded setting was still present at the December 16 cutoff. It describes the inbox's configured timing bounds. Normal Baht Bus delivery times follow a separate path.

| Arbitrum One block | Observation | Delay blocks | Delay seconds |
| --- | --- | ---: | ---: |
| 505,164,963 | Last pre-gap delivery | 28,800 | 345,600 |
| 522,546,033 | Before the owner transaction | 28,800 | 345,600 |
| 522,546,034 | After the owner transaction | 648,000 | 7,776,000 |
| 522,548,907 and 522,550,529 | First and last recovery deliveries | 648,000 | 7,776,000 |
| 533,981,953 | December 16 sample | 648,000 | 7,776,000 |

The future allowances remained 300 blocks and 3,600 seconds at all six reads. A search for `MaxTimeVariationSet` (topic `0xaa6a58dad31128ff7ecc2b80987ee6e003df80bc50cd8d0b0d1af0e07da6d19d`) on this inbox from block 505,164,963 through 533,981,953 found only the November 9 change. Treat restoration as unconfirmed. A later observation should cite its own block and hash.

## Committee signatures

The [mainnet key registration](https://arbiscan.io/tx/0xb524277ec705f798d224f7232bd415fe54c7065c526a7711c2b95c393cfc1448) defines a two-of-three threshold. The inbox count was 2,371 at the cutoff. Batch #0 was initialization. Every batch from #1 through [#2370](https://arbiscan.io/tx/0x496bc8db1a3b73f932650675c346f1208a3d4b89ed5e090f588eb089fb13c6fa) carried a valid version 1 AnyTrust certificate.

| Signing keys | Mask | Batches | Of which recovery batches |
| --- | ---: | ---: | ---: |
| A and B | 3 | 1,605 | 0 |
| A and C | 5 | 765 | 16 |
| B and C | 6 | 0 | 0 |

A, B and C identify key positions. Each certificate identifies the keys that signed a commitment. It cannot establish operator independence, which other servers were online, or whether the data remains retrievable. No full-data fallback publication appears in this mainnet sample. The history does not show whether B and C could sign together with A offline.

## Testnet used both formats

On **June 1, 2026**, the [testnet inbox](https://sepolia.arbiscan.io/address/0xbd4fd30ebc8adc8f216fe15ba03393fb4b5ca749) on Arbitrum Sepolia (421614) recorded three useful events.

1. At 03:57:23 in block 272,664,935, [batch #2407](https://sepolia.arbiscan.io/tx/0x61e5fca21e220028f63783e43258e0098a80e676453a17f9bf6bbf6cb5307756) carried 14,726 bytes of compressed batch data with header `0x00`.
2. At 04:03:40 in block 272,666,349, the inbox [registered a two-of-two keyset](https://sepolia.arbiscan.io/tx/0x5de63b652b6a756eda2f69af0913f820a0c753ce2e6557877050ffbf4dfcf21e).
3. At 04:07:27 in block 272,667,227, [batch #2408](https://sepolia.arbiscan.io/tx/0x46269455110e412c7f60df343166710789a9051ab16b0395e647bef180a7da06) carried a 178-byte certificate with header `0x88`. The aggregate signature verified against both registered keys.

The sizes refer to the batch data field. The two batches share a continuous message boundary and accumulator. The full-data example predates this key registration, so it cannot demonstrate automatic failover on loss of quorum.

## What would demonstrate fallback

In Nitro v3.10.1, the [AnyTrust writer](https://github.com/OffchainLabs/nitro/blob/v3.10.1/daprovider/anytrust/util/util.go#L124-L139) signals fallback on a qualifying storage failure. The [batch poster](https://github.com/OffchainLabs/nitro/blob/v3.10.1/arbnode/batch_poster.go#L1787-L1818) tries any remaining writers and can rebuild for parent-chain publication unless `disable-dap-fallback-store-data-on-chain` is set. Other errors can stop the attempt. This source describes one Nitro release. The effective SickB production build and flags need separate evidence.

An isolated rehearsal with test keys could answer two questions. With A offline, can B and C sign and can a fresh node retrieve and replay the data? With fewer than two signers, does the running poster automatically publish a full batch that a fresh node can replay? Record the build, relevant flags, test conditions, parent receipts and matching replay hashes. Keep the tests off mainnet.

## Read the publication ledger

Each row identifies a batch by sequence number and its transaction by Arbitrum One block hash and index. The first included message is `prevMessageCount`. The last is `newMessageCount` minus one. For example, row #1511 covers indices 111,118 through 124,077. Subtracting the two counts gives 12,960 declared messages.

The inbox accumulator after that batch is `afterAcc`. It should match the next event's `beforeAcc`. The certificate's `data_hash` commits to the batch payload. The `signer_mask` selects positions in the registered keyset, with bit values 1 for A, 2 for B and 4 for C. Empty fields on #0 denote initialization.

## Reproduce the checks

The December 16 review used the public Arbitrum One RPC and historical state from Tenderly, separate from the founder's H#2 archive. The testnet checks used Arbitrum Sepolia. These are reproducible project checks. No outside audit is implied.

1. Confirm chain ID 42161. Read the [SequencerInbox](https://arbiscan.io/address/0x7d3a5b12568dd638e339fadf38374bb67916ee41) at the cutoff hash `0x23d662e8dd69e090a0c900527c366f43f0f9d4aa58eb241125e5994d71225028`. Check `batchCount()` and `inboxAccs(2370)` against the last row of the ledger. The count includes initialization. The initialization row has no signed certificate or posting count arguments.
2. Query `SequencerBatchDelivered` from block 505,164,963 to 522,562,794 in bounded ranges. Expect exactly #1510 through #1527. Match each successful receipt to its transaction and parent block. Check adjacent event accumulators and the exclusive `newMessageCount` against the next `prevMessageCount`. These calls use `addSequencerL2BatchFromOrigin` with selector `0x8f111f3c`. The [event guide](arb-one-recovery-batch-events-2026-12-02.md) gives the topic and original fee checks.
3. For the full ledger, compare block hashes to a trusted node. The review checked transaction and receipt inclusion against the same header and index, recomputed inbox accumulators, verified the registered keys and verified the aggregate BLS signatures over each data hash, timeout and version. See Nitro's [certificate format](https://github.com/OffchainLabs/nitro/blob/v3.10.1/daprovider/anytrust/util/util.go#L392-L480) and [signature implementation](https://github.com/OffchainLabs/nitro/blob/v3.10.1/blsSignatures/blsSignatures.go). The CSV contains public locators and computed results. Fetch original inputs for signature verification.
4. For the six timing samples, match each block hash in the timing CSV and call `maxTimeVariation()` on the inbox at that height with an archive RPC. The return order is delay blocks, future blocks, delay seconds, future seconds. If the provider lacks the historical state, mark that read unavailable.

For example, this read-only call uses Foundry's `cast` with a user-supplied Arbitrum One archive URL. Run it at blocks 522546033 and 522546034 to see the change, then at 533981953 to check the December observation.

```sh
cast call 0x7d3a5b12568dd638e339fadf38374bb67916ee41 \
  'maxTimeVariation()(uint256,uint256,uint256,uint256)' \
  --block 522546033 --rpc-url "$ARBITRUM_ONE_RPC"
```

For the October example, query [SickB mainnet](../docs/developer-start.md#network-configuration). Block 190,000 returned hash `0x406c76ece4b2f395085520053eeab2c057b9a68d59205c6fc5cc98ba2cc2d334`. The node reported batch #1517. This locates a batch for further checking. Verifying its contents requires the actual data.

```sh
cast block 190000 --rpc-url https://rpc-mainnet.sickb.io
cast call 0x00000000000000000000000000000000000000c8 \
  'findBatchContainingBlock(uint64)(uint64)' 190000 \
  --rpc-url https://rpc-mainnet.sickb.io
```

## Which results to cite

- For the incident and the isolated rehearsal, cite [55 Days Behind](../docs/batch-posting-recovery-2026-11-09.md).
- For the founder's original receipts and fees, cite the [December 2 reconciliation](arb-one-recovery-archive-reconciliation-2026-12-02.md).
- For exact delivery times, the inbox settings and the two networks' publication formats, cite this December 16 reference with its block cutoff.

## Open questions

The timing error explains why the old messages needed recovery. It leaves the September trigger unresolved. The [December 3 replay](../docs/independent-mainnet-reconstruction-2026-12-03.md) matched a historical checkpoint on a second founder-operated machine. It does not reproduce the full 306,227-block rehearsal comparison or prove settlement. The [evidence backlog](verification-gaps.md) tracks outstanding checks.

For later changes, use the [engineering update reference](../docs/engineering-workflow.md#updating-an-engineering-record) and preserve the cutoff of this report.
