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
