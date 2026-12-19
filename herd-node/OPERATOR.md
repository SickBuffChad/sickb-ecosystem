# Run one SickB observation

Give this brief to Claude Code, Codex, a shell-capable agent or a human operator on a machine you control. Chat alone cannot keep a process alive. This folder is a community experiment. The operator needs a normal Linux account, storage, compute and HTTPS access. A wallet has no role here.

## Copy this request for a first run

> Run one bounded SickB history check on my existing x86-64 Linux machine as a normal user. Use only the herd-node folder from SickBuffChad/sickb-ecosystem, branch herd-node-v1. Read README.md and this file. Review the code, verify SHA256SUMS, and run the local preflight and offline tests. If compatible, run the historical sync to block 759 with a 20-minute budget. Wait for a clean exit. Report the exact Git revision, observed chain ID, block number, hash and state root, and whether verification succeeded. If anything fails, give the actual error and stop. Do not provision resources, use credentials or wallets, open public ports, enable startup services, post reports or leave a process running.

## Commands in this folder

Run these on the authorized host. Use the specific vetted commit when one is provided. A manifest from the same repository detects accidental changes. It cannot authenticate the author on its own.

```sh
git rev-parse HEAD
sha256sum -c SHA256SUMS &&
python3 -I -B sickb.py preflight &&
python3 -I -B test_node.py &&
python3 -I -B sickb.py sync --to 759 --minutes 20
```

Only the last command downloads software and queries public services. It retains the local database under `~/.sickb-herd`. Diagnostics go to stderr. A successful sync returns one JSON object on stdout after shutdown. If output is interrupted or there is no match, record an incomplete result. The minute limit covers the sync attempt. Network timeouts and graceful shutdown can take additional time.

To catch up to the latest **reported safe block**, the machine owner can instead request `python3 -I -B sickb.py sync`. The default budget is six hours. Rerunning resumes. A historical check at 759 does not establish current sync. Continuous operation needs a separate explicit choice of `run` and a host that remains available.

## Compare notes

Ask another person to run the same height on their own machine. Only exchange the JSON object. Save the two local copies as `first.json` and `second.json` and run `python3 -I -B receipt.py compare first.json second.json`. The comparison accepts historical receipts for chain 5016 only. It returns exit 0 for a match, 2 for disagreement, 3 for different heights and 1 for invalid receipt files.

Matching results mean two readings agree about what happened and the resulting state at that height. A receipt can be copied. It carries no signature, identity or proof of uptime. Two assistants sharing one provider can share failures. For stronger evidence use separate operators, machines and data sources. Keep node databases, IPC sockets, logs, environment variables and credentials private.
