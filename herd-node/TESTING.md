# Reproduction notes

## 19 December 2026 UTC

This experimental release targets two environments. The Android installer uses Linux ARM64 Nitro under QEMU in Termux. The Linux runner uses native x86-64 Nitro. Both pin the same Nitro release, chain settings, genesis fingerprints and checkpoints.

### Observed results

- On a physical Samsung SM-X910 running Android 16, the installer started a chain 5016 follower. Screenshots showed local height 759 and subsequently 82,878. The reported safe reference returned after a Wi-Fi transition. The screenshots document progress. They do not include block hashes or prove complete sync or automatic boot.
- In a separate Linux lab, the ARM64 build under QEMU matched block 117,000 within the first delayed batch. It also matched the recovery endpoint 306,978 and the following block 306,979 against the public reference. Android lifecycle and wake-lock actions were simulated in this lab.
- On Linux x86-64, a fresh installation fetched the pinned Nitro layer, read public data through block 88, compared the result and saved it. The runner reopened the same database, rejected a concurrent instance, passed a historical comparison at 759, checked a later local block and stopped. The final quick check was repeated against saved state.
- A separate network-isolated x86-64 replay used recorded public parent-chain replies and 2,419 AnyTrust files to reconstruct blocks 0 through 405,662. All 22 selected hashes and state roots matched. This was a historical replay in the same lab. Independent community replication remains open.

### Reproduce the common point

Run the Linux quick check in [README.md](README.md) or read the matching height locally in Termux. The Linux and ARM64 lab readings agreed on the following values.

| Field | Value |
| --- | --- |
| Chain ID | 5016 |
| Height | 759 |
| Block hash | `0x1460f7719e64232d5623bd4ab57ad7050fa49e7c6bbca2e4a790e138d22d9282` |
| State root | `0x51410601153cd147f15fe044d03135cf0c1350a5c014cb96324eba0ac2a3115c` |

If you share a reproduction, include your release revision, platform class, observed height, both fingerprints and whether the process resumed saved state. Share no personal identifiers, hostnames, screenshots of private tabs or credentials. A historical match and a match at the current reported safe block answer different questions.

For the publication delay and historical recovery, see the [project evidence](../evidence/batch-publication-2026-12-16.md). The [offline tests](test_node.py) check chain identity, restricted methods, private storage, runtime integrity, duplicate-instance handling, stop paths, mismatches and malformed receipts. They cannot establish live endpoint availability.

### A sandbox that returned HTTP 403

On the first published revision, one external Ubuntu 24.04 workspace reported passing the seven file checksums and all 14 local tests. Its outbound proxy denied the Docker Hub token request at `auth.docker.io`. No Nitro process started and no independent node observation resulted. The Linux 1.0.1 controller identifies that failure by stage, host and status without copying the proxy’s response or a token.

To reproduce the separate **offline** check, inspect [check_record.py](check_record.py) and [record-759.csv](record-759.csv) and run `python3 -I -B check_record.py`. Python reads only local files and needs no third-party package.

The CSV contains the ordered heights, parent hashes, block hashes and state roots queried from the ARM64 lab at 0 through 759. The program checks the file digest, row order, zero parent at genesis and every subsequent parent link. At each height it appends the raw 32-byte block hash and then the raw 32-byte state root to a running SHA-256 digest. It compares that digest at heights 0, 10, 88, 89, 200, 207 and 759 with the recorded prefixes from the network-isolated x86-64 replay. The final digest is `2605e26dece317860ea725cf610165bb951c2d4c7ff6b3fec3670aeaa80a72e3`.

The exercise checks the consistency of supplied fields. It does not recalculate full Ethereum-style block headers, execute transactions, prove who collected the data or prove finality. Both lab environments had the same operator. The two recorded runs used the same upstream client release. A new node receipt requires a genuine local run on an authorized host.
