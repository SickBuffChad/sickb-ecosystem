# Chain identity and genesis dedication (block 10): readback from the public RPC, December 9, 2026

This page records a **newly rerun public-chain check** for [review session 2](../docs/independent-review.md#small-daily-documentation-sessions): chain identity and block 10. It was carried out by an external developer in the SickB ecosystem (BuffaBull), with AI-assisted tooling, from a machine not operated by SickB. It is **not a security review** and does not confirm anything beyond the values listed below.

## Result

Every value in the [founder-supplied genesis receipt](genesis-block-10.md) was reproduced. No mismatch was found, and every method used answered without error.

All values refer to SickB Chain mainnet, chain ID 5016.

| Check | Founder record | Observed December 9, 2026 | Match |
| --- | --- | --- | --- |
| Chain ID | 5016 (`0x1398`) | `0x1398` | yes |
| Block 10 hash | `0xe1795c3080e517d228eab2b03f00aad9d346c13bff6d37cc614628cae40fe18b` | same | yes |
| Transaction | `0xaf525995884b1c6f0b0086ff5554ec952523d095ce2dbc3f66d213954da99ab8` | in block 10 at index 1 | yes |
| Receipt status | Success | `0x1` | yes |
| Created contract | `0x86734D2fc365231b8502254e08aE635Ae949DA0A` | same (lowercase in RPC) | yes |
| Sender | `0xCa6930D3d3Af5ff8b086276Dc9b237C51C956BAa` | same (lowercase in RPC) | yes |
| Gas used | 382385 | `0x5d5b1` (382385) | yes |
| Gas price | 0.1 gwei | effective `0x5f5e100` (0.1 gwei) | yes |
| Event | `GenesisProclamation` | one log from the contract; topic0 `0xd8d00ca6d898124a1ebfee8ce542f12dd633d882727fa9b6386960e99a397585` = `keccak256("GenesisProclamation(string,address,uint256)")`; indexed address = sender; decoded string identical to `getMessage()`; uint256 = `0x6a207ff9`, the block 10 timestamp | yes |
| `messageHash()` | `0x34c0404f3fe18f5a68027de66dc43c9252855d7a1d6599af0e04af1a1355ac7c` | same | yes |
| `getMessage()` text | quoted in the genesis page | byte-identical to the quoted text (907 bytes) | yes |
| SHA-256 of message file | `df41ef3015e9f73f7154a0755c76189a7173e8d6be95a290ed0e9fa892e0b1fa` | SHA-256 of the onchain `getMessage()` string: same | yes |

Two further observations follow from the readback:

- `messageHash()` equals `keccak256` of the bytes returned by `getMessage()`. Both calls returned identical values at block 10 and at the head block below.
- The documented SHA-256 digest is the digest of the exact onchain string, without a trailing newline.

## As-of reference

| Field | Value |
| --- | --- |
| Observed | 2026-12-09 15:57:42 UTC |
| Source | `https://rpc-mainnet.sickb.io`, the public read-only RPC listed in [Developer start](../docs/developer-start.md#network-configuration) |
| Chain | SickB Chain mainnet, chain ID 5016 |
| Head block at observation | 381350, hash `0x83eb253f22f318841fd794237878e322f443b7b56c91b270464e2588b474e0b0`, timestamp 2026-12-09 15:56:22 UTC |
| Block 10 | timestamp 2026-06-03 19:26:49 UTC, parent hash `0x54c4ab7b344fc9ed9e478faebbde2b466bbb941690d0cf2720f759b67ec7b225` |
| Genesis contract code | 1387 bytes, `keccak256` `0xb0223f35619c720c61476192b92d7cfc1af8ce91389b54783d7b3af342e5e54c`, identical at block 10 and at the head block |
| Repository state compared against | `main` at `4662af3` |

## Context: blocks 0 to 9

Every block from 1 to 10 starts with an ArbOS internal transaction (type `0x6a`); in block 10 this is `0xf14bbf5ede75b060bead7b833624cebeb7ae9d9cc5bf2ae2b397685af6c7c52b` at index 0. Block 0 contains no transactions. In addition:

- Blocks 1, 3, 5 and 7 each contain a retryable submit/redeem pair (types `0x69`, `0x68`).
- Blocks 2, 4, 6 and 8 each contain one keyless contract creation: a pre-EIP-155 legacy transaction with nonce 0 and no chain ID. The created addresses match well-known deterministic deployments:
  - block 2: `0x4e59b44847b379578588920ca78fbf26c0b4956c` (Arachnid CREATE2 proxy)
  - block 4: `0xce0042b868300000d44a59004da54a005ffdcf9f` (ERC-2470 singleton factory)
  - block 6: `0x7a0d94f55792c434d74a40883c6ed8545e406d12` (Zoltu deterministic deployment proxy)
  - block 8: `0x1820a4b7618bde71dce8cdc73aab6c95905fad24` (ERC-1820 registry)

  These were identified by address only; their code was not compared.
- Block 9 contains a deposit transaction (type `0x64`) crediting the founder sender address. Its `from` value, `0xdb7a30d3d3af5ff8b086276dc9b237c51c957cbb`, is the parent-chain alias of that same sender address. The block 10 deployment is the sender's first transaction (nonce 0).

This is consistent with the founder's description of block 10 as the first deliberate application transaction. It is an interpretation of transaction types and addresses, not an independent check of who submitted the keyless deployments.

## Method

Read-only JSON-RPC calls only. No wallet, signature or credential was used.

~~~bash
RPC=https://rpc-mainnet.sickb.io

curl -sS $RPC -H 'content-type: application/json' \
  --data '{"jsonrpc":"2.0","id":1,"method":"eth_chainId","params":[]}'

curl -sS $RPC -H 'content-type: application/json' \
  --data '{"jsonrpc":"2.0","id":2,"method":"eth_getBlockByNumber","params":["0xa",false]}'

curl -sS $RPC -H 'content-type: application/json' \
  --data '{"jsonrpc":"2.0","id":3,"method":"eth_getTransactionReceipt","params":["0xaf525995884b1c6f0b0086ff5554ec952523d095ce2dbc3f66d213954da99ab8"]}'
~~~

The contract reads used `eth_call` against `0x86734D2fc365231b8502254e08aE635Ae949DA0A` on chain 5016, with selectors `0x30444017` for `messageHash()(bytes32)` and `0xce6d41de` for `getMessage()(string)`. Each was called once at block `0xa` and once at head block 381350. The digests were computed locally from the decoded string: `keccak256` with ethers v6 and SHA-256 with the Node.js `crypto` module. Blocks 0 to 9 were read with `eth_getBlockByNumber` including full transaction objects, and the four contract creations with `eth_getTransactionReceipt`. The text comparison was a byte comparison of the decoded string against the quoted paragraph in `genesis-block-10.md` at commit `4662af3`.

Foundry equivalent:

~~~bash
RPC=https://rpc-mainnet.sickb.io
cast chain-id --rpc-url $RPC
cast block 10 --rpc-url $RPC
cast receipt 0xaf525995884b1c6f0b0086ff5554ec952523d095ce2dbc3f66d213954da99ab8 --rpc-url $RPC
cast call 0x86734D2fc365231b8502254e08aE635Ae949DA0A 'messageHash()(bytes32)' --rpc-url $RPC --block 10
cast call 0x86734D2fc365231b8502254e08aE635Ae949DA0A 'getMessage()(string)' --rpc-url $RPC --block 10
~~~

The raw JSON responses are not stored in this repository. The commands above reproduce them.

## Scope and limits

- **Evidence type:** a newly rerun public-chain check by an external developer. Not a security review and not a third-party audit.
- **Single snapshot:** one observation at the time above. It does not show uptime, history beyond block 10 or the state of any other contract.
- **Single RPC:** the public RPC listed in Developer start is operated by SickB. This check confirms that it returns data consistent with the founder record. It is not a reconstruction from parent-chain data. A founder-operated reconstruction is described separately in the [December 3 report](../docs/independent-mainnet-reconstruction-2026-12-03.md); that report does not record block 10 values.
- **Not checked:** the link from block 10 to its parent-chain batch, contract source verification, the Ethereum-side contract at the same hexadecimal address, and any other entry in the [evidence backlog](verification-gaps.md).
