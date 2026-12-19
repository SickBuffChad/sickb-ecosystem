# Run one SickB observation

Give this brief to Claude Code, Codex, a shell-capable agent or a human operator on a machine you control. Chat alone cannot keep a process alive. This folder is a community experiment. The operator needs a normal Linux account, storage, compute and HTTPS access. A wallet has no role here.

## If the workspace cannot reach Docker Hub

A proxy denial at `auth.docker.io` happens before the official Nitro build downloads. A successful local preflight checks only the host. Respect the network policy. Use an approved computer for a real node. If you already have the repository and want a **record check only**, give the agent this brief.

> Inspect herd-node/check_record.py and record-759.csv. Work entirely offline. From herd-node, run `python3 -I -B check_record.py` using the Python standard library. Report the recorded block, number of checked parent links and number of matching digests. State explicitly that you did not start a node, replay transactions or query a live chain. Do not substitute this for a request to run a node.

That check reads the supplied records for 760 blocks. It works without Docker, Nitro, a public RPC, an administrator account or a package installation. A current checkout or the two files above suffices. If a real node check is denied, return the failure first. An offline result has a different type and cannot be used as a fresh node receipt.

## Copy this request to check the original headers offline

> Inspect the supplied herd-node files and [header notes](headers/README.md). With networking off, verify SHA256SUMS and run `python3 -I -B headers/check_headers.py` from herd-node. Report how many header hashes you recomputed, whether all links and the entire rebuilt CSV matched, the block 759 hash and which fields you read directly. Explain what an independent operator still has to verify. No software installation, node startup, wallet, RPC access or external reporting.

This second offline option lets a reviewer compute every block hash even when they cannot run Nitro. The script reads the recorded state roots from the headers. Only execution can independently reconstruct the state. If you have a separately obtained block 759 hash, the optional `--trusted-hash` flag compares it with the result.

## Copy this request for a real node run

> Run one bounded SickB history check on my existing x86-64 Linux machine as a normal user. Use only the herd-node folder from SickBuffChad/sickb-ecosystem, branch herd-node-v1. Read README.md and this file. Review the code, verify SHA256SUMS, and run the local preflight and offline tests. If compatible, run the historical sync to block 759 with a 20-minute budget. Wait for a clean exit. Report the exact Git revision, observed chain ID, block number, hash and state root, and whether verification succeeded. If anything fails, give the actual error and stop. Do not provision resources, use credentials or wallets, open public ports, enable startup services, post reports or leave a process running.

The published branch is `herd-node-v1`. Use the exact requested revision. The default branch contains project documentation.

## Commands in this folder

Run these on the authorized host. Use the specific vetted commit when one is provided. A manifest from the same repository detects accidental changes. It cannot authenticate the author on its own.

```sh
git rev-parse HEAD
sha256sum -c SHA256SUMS &&
python3 -I -B sickb.py preflight &&
python3 -I -B test_node.py &&
python3 -I -B sickb.py sync --to 759 --minutes 20
```

Only the last command downloads software and queries public services. It needs permission for outbound HTTPS. The temporary relay listens on loopback only. It retains the local database under `~/.sickb-herd`. Diagnostics go to stderr. A successful sync returns one JSON object on stdout after shutdown. If output is interrupted or there is no match, record an incomplete result. The minute limit covers the sync attempt. Network timeouts and graceful shutdown can take additional time.

To catch up to the latest **reported safe block**, the machine owner can instead request `python3 -I -B sickb.py sync`. The default budget is six hours. Rerunning resumes. A historical check at 759 does not establish current sync. Continuous operation needs a separate explicit choice of `run` and a host that remains available.

## Compare notes

Ask another person to run the same height on their own machine. Only exchange the JSON object. Save the two local copies as `first.json` and `second.json` and run `python3 -I -B receipt.py compare first.json second.json`. The comparison accepts historical receipts for chain 5016 only. It returns exit 0 for a match, 2 for disagreement, 3 for different heights and 1 for invalid receipt files.

Matching results mean two readings agree about what happened and the resulting state at that height. A receipt can be copied. It carries no signature, identity or proof of uptime. Two assistants sharing one provider can share failures. For stronger evidence use separate operators, machines and data sources. Keep node databases, IPC sockets, logs, environment variables and credentials private.

## Network permissions for the real run

The Linux preflight lists hosts without probing them. A new installation requests an anonymous download token from `auth.docker.io` and the pinned layer from `registry-1.docker.io`. GitHub access is separate. Docker can redirect to an HTTPS delivery host which varies by region and time. During replay the process reads `arb1.arbitrum.io`, `das.sickb.io` and `rpc-mainnet.sickb.io`.

A direct HTTP 401, 403 or 407, or a recognized proxy tunnel denial with one of those codes, is a stop condition. Keep credentials, raw network traces, authorization headers and redirected download URLs private. A host name and status code suffice for the machine owner to diagnose access. Only proceed where those connections are authorized. There is no alternate proxy or mirror selection in this kit.
