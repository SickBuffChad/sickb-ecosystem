# Rebuild the block hashes through 759

The CSV gives you a list of answers. These files also give you the **bytes the node hashed**. You can reproduce every block hash and reconstruct the CSV even if your workspace cannot run Nitro.

From the `herd-node` directory, review the code and use a standard Python 3.10+ installation.

```sh
sha256sum -c SHA256SUMS &&
python3 -I -B headers/check_headers.py
```

A successful run emits one JSON object of type `offline-header-check`. Expect 760 recomputed hashes, 759 parent links, seven cumulative matches and an exact CSV match. No software downloads, internet access, wallet, private keys or running services are needed. The output belongs to a different category from a local node receipt. The two checks cannot be used interchangeably.

## What you can conclude

- The header of each block names the hash of the previous block. The script starts with a zero parent at genesis and checks each link against the hash it computed from the previous header.
- A state root is a fingerprint of the resulting balances, contracts and other chain state. The root is part of the header. You have checked that the root was included in the hashed bytes. Rebuilding that state would require executing the chain.
- The chain ID 5016 comes from the lab observation. These header bytes alone cannot authenticate their origin, tell you which chain is canonical, prove that anyone is still online or establish settlement on Arbitrum or Ethereum.

**Have a separate reference?** Obtain a block 759 hash from an operator or data source you trust independently. Append `--trusted-hash` followed by their full 0x-prefixed block hash to the command above. The check exits unsuccessfully on disagreement. Without this option, `suppliedHashMatched` is null. Copying the value from this folder adds no evidence.

## How to check the work another way

1. Base64-decode `headers-759.zlib.b64` and decompress the zlib stream. The 118,526 compressed bytes expand to 417,761 bytes. The lab exported these public headers via Nitro’s local `debug_getRawHeader` method.
2. Starting at byte zero, read a two-byte unsigned big-endian length and then exactly that many bytes. Repeat through block 759. The length prefix belongs to the archive only.
3. Compute Ethereum **Keccak-256** over each complete RLP header, including its list prefix. Standard SHA3-256 uses different padding. The script uses [Gilles Van Assche’s CC0 XKCP reference](https://github.com/XKCP/XKCP/blob/712fabccd5d611459533d554814e00537742624c/Standalone/CompactFIPS202/Python/CompactFIPS202.py) unchanged. The lab also checked all 760 headers with OpenSSL KECCAK-256.
4. Each header in this range is a flat 16-field list. Use zero-based field 8 for height, field 0 for the parent and field 3 for the state root. Rebuild `../record-759.csv` from those fields and the computed hash. The CSV contains a header row and ASCII lines terminated by LF.
5. The existing `../check_record.py` logic checks the reconstructed rows and their cumulative SHA-256 fingerprints against the recorded x86-64 replay at seven points. Both lab runs share an operator and a client release.

## Earlier references

The [December 9 public RPC readback](https://github.com/SickBuffChad/sickb-ecosystem/blob/56d24fa2087ca4c65bde3ab0cc3e0474d1a7100a/evidence/genesis-block-10-readback-2026-12-09.md) reports the block 10 hash. The script checks that value. It covers the early history through 10 only.

The SickB RPC associated 759 with batch 82. Its [Arbitrum One transaction](https://arbiscan.io/tx/0xd752a526db2d69aa849f63fe27996988563ac4368399949ab3bf10c035027514) delivered batch 82 to the inbox at Arbitrum block 483,073,911. A batch delivery records an input commitment. It does not certify the resulting SickB state root. The offline command makes no calls to either service.
