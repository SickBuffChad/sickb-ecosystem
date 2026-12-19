# SickB Herd Node

**Rebuild SickB history on your own machine.** A Samsung tablet running Termux crossed block 759. Have your machine work out the same block hash and state root. The hash identifies the block. The state root is a fingerprint of the balances, contracts and other state that resulted.

No wallet, tokens or gas are needed. You supply the device, power, storage and internet. This experimental follower uses the public Nitro build to replay posted SickB batches. It does not sign, sequence, stake, serve a public RPC or enroll you in a network.

[**Give the task to a terminal agent**](OPERATOR.md) · [What a match proves](#what-a-match-proves) · [Test notes](TESTING.md)

## Get the files

Use a regular account on **Linux x86-64 with glibc** or **64-bit ARM Android in Termux**. Linux needs Python 3.10+, Git, Bash, CA certificates and sha256sum. In Termux, install Git with `pkg install git` if needed. Keep at least 4 GiB free to start and leave room for the database to grow. Budget several hours for initial sync. Run from private storage on a device you control.

```sh
git clone --depth 1 --single-branch --branch herd-node-v1 https://github.com/SickBuffChad/sickb-ecosystem.git sickb-herd &&
cd sickb-herd/herd-node &&
sha256sum -c SHA256SUMS
```

Review the files first. Stop if a checksum fails. The manifest checks file integrity within this checkout. For repeatable runs, record `git rev-parse HEAD` and use that revision again. Choose the section for your platform.

## Checking a record when downloads are restricted

If you only have Python and a copy of this folder, run `python3 -I -B check_record.py`. This checks recorded block links and seven cumulative digests from the lab. It uses no network, starts no node and replays no transactions. It returns `offline-record-check`, which is deliberately separate from a live runner’s historical receipt.

To **rebuild the block hashes yourself**, run `python3 -I -B headers/check_headers.py`. It hashes all 760 original headers offline and reconstructs the CSV, including the state roots it reads from each header. Transaction execution requires a node. [See the method, trust limits and prior references](headers/README.md).

## Linux

### Try one historical block

```sh
python3 -I -B sickb.py preflight &&
python3 -I -B test_node.py &&
python3 -I -B sickb.py sync --to 759 --minutes 20
```

The first two commands stay local. Preflight lists the [required hosts](OPERATOR.md#network-permissions-for-the-real-run) without testing network access. The third downloads a SHA-256-pinned 104 MB layer from Docker Hub on the first run, starts Nitro, checks height 759 against the public SickB RPC, saves to `~/.sickb-herd/data` and exits. No Docker daemon is required. A match prints one JSON receipt. If the time budget runs out, repeat the last command to resume. The network or shutdown may take extra time. This target only checks history through the specified height.

### Catch up or stay online

| Goal | Command |
| --- | --- |
| Catch up to the reported safe block, compare both fingerprints, save and exit | `python3 -I -B sickb.py sync` |
| Keep following posted batches in the foreground | `python3 -I -B sickb.py run` |
| Check progress from a second terminal in this folder | `python3 -I -B sickb.py status` |
| Compare the latest available local height with the public reference | `python3 -I -B sickb.py verify` |
| Stop gracefully from a second terminal | `python3 -I -B sickb.py stop` |

Choose one of `sync` or `run` at a time. Both use the same saved state. Full `sync` has a six-hour budget by default. It requires Nitro to report that syncing has finished and checks the current reported safe block again before returning a receipt. Use `--minutes 720` with `sync` for a longer window. `run` stays attached to the terminal until you press Ctrl+C or stop it. After restarting the host, rerun the desired command. The Linux program installs no service or boot hook.

## Android with Termux

Use a current ARM64 Termux installation from a trusted source. The standalone Android installer starts a background node, installs missing Python, curl and QEMU packages with `pkg`, downloads about 129 MB of pinned Linux software and creates startup hooks. Review those effects before running it.

```sh
bash sickb-install.sh
```

| Goal | Command |
| --- | --- |
| See local height and the reported safe block | `sickb status` |
| Watch progress, then leave the display with Ctrl+C | `sickb watch` |
| Check one local block against the public reference | `sickb verify` |
| Save and pause, including across reboots | `sickb stop` |
| Resume from saved data | `sickb start` |
| Disable the shared Termux wake lock request and restart if running | `sickb wake off` |

Data stays under `~/.sickb/data`. The launcher is `$PREFIX/bin/sickb`. Startup files are `~/.termux/boot/60-sickb` and `$PREFIX/etc/profile.d/60-sickb.sh`. For automatic startup after reboot, install the compatible [Termux:Boot](https://github.com/termux/termux-boot) add-on from the same distribution as Termux, open it once and allow background use. Otherwise opening an interactive Termux Bash session resumes an unpaused node. Android can still stop background processes. An abrupt shutdown can require replay of recent blocks.

Leave the tablet ventilated and monitor power and data use. The default wake lock can draw battery. Clearing Termux data or uninstalling it can erase the database. Keep the node in private app storage.

## Compare two machines

While both nodes are running, choose a height both have reached. In this folder, run the line for each device.

```sh
# Android
python -I -B receipt.py termux 759

# Linux
python3 -I -B receipt.py linux 759
```

These commands read private local sockets only. You can also use the final JSON from Linux `sync --to 759`. Share only the one-line JSON with someone you choose. Save the two readings in separate files and compare on Linux.

```sh
python3 -I -B receipt.py compare first.json second.json
```

With Termux use `python` in place of `python3`. A different height means you need a common block. If hashes or roots differ at the same height, keep both readings, pause reliance on the result and check another source. Do not discard your database to force a match.

## What a match proves

SickB is chain **5016**. It posts batches to **Arbitrum One 42161**, which posts its own batches to Ethereum. The follower reads public Arbitrum One history and SickB AnyTrust data. Nitro executes that history locally. The public SickB RPC supplies a comparison point. New transactions can appear before their batches post.

A match means the compared block hash and state root agree. A copied receipt cannot prove who ran the code. Independent people can distribute verification by running their own copies. The software and public inputs are shared, so checks can share faults. This does not prove Ethereum finality or decentralize sequencing, batch posting or the AnyTrust committee. There is no public node count or reward claim.

### Trust and recovery

- The pinned build is [Offchain Labs Nitro v3.10.1-d7f07be](https://github.com/OffchainLabs/nitro/tree/d7f07be). This repository contains runner source. Nitro downloads directly from its publisher and remains subject to its own terms. Use a dedicated non-root environment.
- Public inputs are `https://arb1.arbitrum.io/rpc`, `https://das.sickb.io/get-by-hash/` and `https://rpc-mainnet.sickb.io`. Those providers can observe requests and network addresses. Docker Hub serves runtime downloads. Avoid fleets of parallel starts on shared public endpoints.
- The process uses a private local IPC socket and a temporary loopback relay. Keep sockets and logs private. Never publish a node folder, wallet file, credentials or seed phrase. The programs contain no remote report destination.
- **Reference unavailable** means the public comparison is unavailable. The local block can still advance. Reconnect, complete any Wi-Fi sign-in and let the runner retry. The pinned checkpoint can remain at 88 until 306,978.
- Keep more than 2 GiB free. If low on storage, stop, free space elsewhere and resume. A mismatch, stale reference or missing receipt is reason to investigate. An earlier successful check says nothing about the current head.
- This project is separate from the [Windows Node Runner](../docs/node-runner-status-2026-12-08.md). It does not manage or remove a Windows installation.
