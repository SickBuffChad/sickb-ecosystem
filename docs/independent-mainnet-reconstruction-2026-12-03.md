# From Genesis to Mainnet: SickB's Independent Nitro Reconstruction

**Engineering evidence report | December 3, 2026**  
**SickB Chain | Chain ID 5016 | Arbitrum Orbit AnyTrust | Parent: Arbitrum One (42161)**

## Result

**Subsequent update:** [December 7 community release](node-runner-community-release-2026-12-07.md) records the publicly distributed Windows 0.1.0 package and fresh reconstruction with public read endpoints. This original experiment remains a founder-operated test as described below.

A second machine, a founder-operated laptop running Docker in WSL2, initialized SickB Chain from genesis and reconstructed its published history through block **366,673**. The node used the parent-chain RPC and three historical AnyTrust REST endpoints, reached a reported synchronized state (`eth_syncing: false`), and reproduced the exact November 9 recovery endpoint block hash at **306,978**.

The measured interval from initial Nitro startup to the last recorded block was **2 hours, 8 minutes, 11.374 seconds**, including one controlled restart following a historical retrieval timeout. This is an observed run, not a general synchronization performance guarantee.

This extends the [November 9 engineering incident report](batch-posting-recovery-2026-11-09.md) and [December 2 evidence reconciliation](../evidence/arb-one-recovery-archive-reconciliation-2026-12-02.md). The earlier evidence established successful parent-chain publication and accumulator continuity; this run additionally demonstrates fresh local reconstruction through the recovered history and an exact historical checkpoint match.

## Test configuration

| Component | Recorded configuration |
| --- | --- |
| Node software | `offchainlabs/nitro-node:v3.10.1-d7f07be` |
| Chain | SickB Chain, 5016 |
| Parent chain | Arbitrum One, 42161 |
| Genesis block | 0 |
| Parent deployment block | 469493710 |
| Initial ArbOS version | 32 |
| DA mode | AnyTrust, three REST endpoints |
| Parent RPC and REST transport | Local SSH forwards to founder-operated infrastructure |
| Sequencing / delayed sequencing | Disabled |
| Batch posting / staking | Disabled |
| DA RPC aggregator | Disabled |
| Execution forwarding target | `null` |
| Archive execution caching | Disabled |
| Final AnyTrust request timeout | `60s` |
| Local JSON-RPC | Loopback only, `127.0.0.1:28548` |

The chain information file was copied from the existing deployment configuration. The operator reports that no production blockchain database, snapshot, or production signing keys were copied. The supplied logs corroborate fresh initialization, including `ancients=0`, `genesisBlockNr=0` and writing block zero. The Compose configuration mounts a local data directory and read-only configuration directory, with no production key mount. A locally generated JWT file is mentioned in the logs; its contents are not included in the archive.

This is independent execution on a separate machine, **not** independent third-party operation or a test independent of founder-operated RPC and data availability infrastructure. It is a non-sequencing full node, not an active staking or fraud-proof validator. The local node derives its history from parent-chain messages rather than using the live SickB sequencer RPC as its source.

## Observed timeline

All times below are UTC on December 3, 2026. Log timestamps denote the laptop's observation or processing time, not the original parent-chain inclusion time.

| UTC | Event |
| --- | --- |
| 19:41:01.018 | Nitro starts, revision `v3.10.1-d7f07be` |
| 19:41:02.105 | Initialization begins with `ancients=0` and genesis block 0 |
| 19:41:02.113 | Genesis block written |
| 19:41:05.170 | Inbox tracker reaches batch count 1, message count 1 |
| 20:24:45.616 | Batch count 1511, message count 111118, parent block 505164963 |
| 20:24:46.618 | Block 111117 created, abbreviated hash `c17ac1..59575e` |
| 20:37:15.557 | AnyTrust payload retrieval reports `context deadline exceeded` |
| 20:43:08.805 | Separate parent RPC header request reports a deadline exceeded |
| 21:00:50.964 | Controlled SIGINT shutdown begins |
| 21:00:51.367 | Nitro restarts after the operator increases the DA request timeout |
| 21:00:54.333 | Existing block 111117 and its recorded hash loaded |
| 21:40:38.970 | Batch count 1527, message count 306979, parent block 522550529 |
| 21:40:39.628 | Block 111118 created, crossing the pre-recovery boundary |
| 21:49:08.911 | Batch count 2113, message count 366397 |
| 21:49:09.510 | Batch count 2114, message count 366507, parent block 529875646 |
| 21:49:11.390 | Batch count 2115, message count 366674, parent block 529890135 |
| 21:49:12.392 | Block 366673 created, abbreviated hash `6eb466..a6beb7` |

After restarting, 39 minutes 47.603 seconds elapsed before the recovery message range was accepted. A further 8 minutes 33.422 seconds elapsed before the last recorded block. A later captured JSON-RPC response returned `eth_syncing: false`; the archive does not include a timestamped current-head comparison with the live SickB sequencer.

## Historical AnyTrust retrieval interruption

The original run reached block 111117, the execution boundary immediately preceding the recovered range. It then logged:

```text
ERROR[12-03|20:37:15.557] Couldn't fetch AnyTrust batch contents   err="context deadline exceeded"
WARN [12-03|20:37:15.562] error reading inbox                      err="context deadline exceeded"
```

The operator separately reported successful retrieval of batch #1511 from all three REST endpoints, including native AnyTrust payload hash validation using `anytrusttool`. A manual DAS1 request took approximately 5.87 seconds. Those separate command outputs are not contained in this archive. No historical payload repair was performed in the reported session.

The Nitro source at the tested revision explains why the DA setting is relevant, even though the CLI description refers to Store requests:

- [AnyTrust configuration](https://github.com/OffchainLabs/nitro/blob/d7f07be/daprovider/anytrust/config.go) defaults `RequestTimeout` to five seconds.
- [Provider factory](https://github.com/OffchainLabs/nitro/blob/d7f07be/daprovider/anytrust/provider_factory.go) wraps the DA reader using that value.
- [Reader timeout wrapper](https://github.com/OffchainLabs/nitro/blob/d7f07be/daprovider/anytrust/timeout_wrapper.go) applies the deadline to `GetByHash`.

The operator increased the local configuration value to:

```json
{
  "node": {
    "da": {
      "anytrust": {
        "request-timeout": "60s"
      }
    }
  }
}
```

This is a configuration fragment, not a complete node configuration. The final configuration and restart logs are preserved. No database reset was performed: the shutdown persisted block 111117 and the restarted process loaded that same block and hash.

During the shutdown, a canceled `eth_getLogs` call showed the inbox reader scanning older parent-chain ranges. Subsequent operator packet captures showed advancing historical ranges of approximately 10,000 blocks per request. Those captures are not in this archive. The [inbox reader source](https://github.com/OffchainLabs/nitro/blob/d7f07be/arbnode/inbox_reader.go) shows how a retry can resume from the last delayed-message parent-chain position and skip already tracked sequencer batches.

The restarted run traversed the recovered batches without another recorded AnyTrust retrieval failure. The larger deadline is a plausible mitigation supported by the source and successful run, not a proven sole root cause or controlled A/B test. The archive contains the final 60-second configuration, not the original pre-change file. The separate parent RPC timeout also remains unexplained.

## Recovery message-count reconciliation

Nitro's logged batch count is a count, not the zero-based batch sequence number. The two tracker observations match the existing [recovery ledger](../evidence/data/arb-one-recovery-message-counts-2026-12-02.csv):

| Boundary | Tracker batch count | Last batch sequence | Message count | Parent block |
| --- | ---: | ---: | ---: | ---: |
| Before recovery | 1511 | 1510 | 111118 | 505164963 |
| After recovery | 1527 | 1526 | 306979 | 522550529 |
| Delta | 16 | | 195861 | |

The tracker accepted the 16 recovered batches as a group in the observed log output. This is consistent with the December 2 message-count ledger and accumulator checks. It is not 16 separately logged acceptance timestamps. Subsequent execution advanced past the complete recovered range.

**December 16 follow-up.** The [public Arbitrum One receipt check](../evidence/batch-publication-2026-12-16.md#mainnet-recovery) matches both tracker boundaries above. It also identifies the signing keys for each recovery batch. This replay tested access to historical data. Losing signing quorum and switching to full-data publication would be a [separate test](../evidence/batch-publication-2026-12-16.md#what-would-demonstrate-fallback).

## Exact historical checkpoint match

The December 2 reconciliation records the expected SickB block 306978 hash from the original H#2 archive. The supplied laptop response to `eth_getBlockByNumber` returns block `0x4af22` (306978) with exactly that hash:

```text
Expected: 0xc14759cc06f2cc0c0d98073f4b0f9dd651e570fd1b38ab12060afd1d04ab24da
Actual:   0xc14759cc06f2cc0c0d98073f4b0f9dd651e570fd1b38ab12060afd1d04ab24da
Result:   MATCH
```

Additional fields captured from the reconstructed block:

| Field | Value |
| --- | --- |
| Block timestamp | November 9, 2026, 02:57:37 UTC |
| State root | `0xf5d9b0fefb310f35bb2bfe3aa2288f3c1b517363757f468f6909c74e11d35b07` |
| Parent hash | `0xb8632de2148345332dbb85518d3057ea75e6e2a78f19daf0ba57083daf8f6daa` |

The state root is recorded for subsequent direct comparison. The current review matched the returned block hash against the published reference, not a separate recomputation of the block header hash or an exhaustive block-by-block comparison.

The laptop also processed batches after the December 3 parent-node upgrade: tracker count 2114 corresponds to batch #2113, and count 2115 to #2114. This is corroborating evidence of subsequent publication and retrievability, not a substitute for direct post-upgrade production receipt and health checks.

## Source archive and review scope

Source: `sickb-independent-reconstruction-2026-12-03.tar.gz`.

Archive SHA-256:

```text
6a20b9cba87a7c12e8dac8dba3d12f608ac00b16b3906c55459f79de35e259bd
```

All six member checksums in `SHA256SUMS` were recomputed from the uploaded archive bytes and matched. The archive contains the following files (in addition to the checksum manifest):

- `chain-info.json`
- `docker-compose.yml`
- `nitro-sync.log` (8,917 lines)
- `node-config.json`
- `recovery-block-306978.json`
- `sync-status.json`

Chain information SHA-256: `d9e3bd43000db9e5aa4ac125d26d6ddff7f20fc7bcd0f4ced8adceb33ce10a6b`.

The reviewed archive contains no apparent private signing keys, JWT contents, credentials, or non-loopback infrastructure IP addresses. It does contain a local node identity and operational details. The raw archive remains private; the report publishes only selected evidence, public chain references and non-secret configuration characteristics. Checksums prove consistency with the supplied manifest, not independent provenance or tamper-proof attestation.

## Remaining engineering work

- Compare historical block hashes across a fixed range against the production node using read-only RPCs. Establish the genesis hash, recovery boundary, recovery endpoint, and a fixed current published head as explicit checkpoints.
- Preserve a timestamped production-versus-laptop head and state-root comparison.
- Reproduce the installer workflow on an external operator's clean system with supported RPC and DA endpoint access. The localhost SSH topology is a founder-operated test environment, not a public node discovery or distribution solution.
- Address historical scan efficiency and document measured setup costs, resource requirements and data retention assumptions.
- Investigate the logged `latestWasmModuleRoot not set` warning before enabling watchtower or validator functions. This run does not establish fraud-proof validation readiness.

The run had initial genesis/snapshot warnings followed by successful initialization, a DA timeout, a parent RPC timeout, and a DA close warning during restart. A later invalid hex argument RPC warning was observed after catch-up. These are preserved rather than omitted from the engineering record. No additional claim of zero errors is made.

## Conclusion

On November 9, SickB restored publication of 195,861 previously unpublished messages to Arbitrum One. On December 2, the receipt, calldata and accumulator evidence was reconciled. On December 3, a second machine reconstructed the published history from genesis, crossed the November recovery boundary, reached a reported synchronized state, and reproduced the exact previously recorded recovery endpoint block hash.

This is a concrete advance in reproducibility for SickB Node v0.1. It demonstrates local reconstruction using the live parent-chain and AnyTrust data, while leaving broader historical comparison, third-party operation and validation readiness as separate engineering tasks.

---
*SickB Digital LLC | Founder-operated engineering evidence | December 2026.*
