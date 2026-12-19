#!/usr/bin/env python3
"""Read a local SickB fingerprint or compare two JSON receipts. No network requests."""

import argparse
import json
import os
import re
import socket
import stat
import sys
from pathlib import Path

CHAIN = 5016
MAX = 2**53 - 1
GENESIS_HASH = "0x0e03d8da813ee7c3b0d0c682691176b77c4c5a7a9510dbdb97af7edffe729785"
GENESIS_ROOT = "0x1688dbe49e91bfa8bf1cf8719cc67fa74947e5fadd7dfa520ce0b299a8cd2ef3"
HEX32 = re.compile("0x[0-9a-fA-F]{64}")


def need(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, "Duplicate key.")
        out[key] = value
    return out


def validate(item):
    need(
        type(item) is dict
        and set(item) == {"kind", "chainId", "block"}
        and item["kind"] == "local-history"
        and type(item["chainId"]) is int
        and item["chainId"] == CHAIN,
        "Expected a SickB 5016 local history receipt.",
    )
    b = item["block"]
    need(
        type(b) is dict
        and set(b) == {"height", "hash", "root"}
        and type(b["height"]) is int
        and 0 <= b["height"] <= MAX
        and all(type(b[k]) is str and HEX32.fullmatch(b[k]) for k in ("hash", "root")),
        "Invalid block number, hash or root.",
    )
    return dict(height=b["height"], hash=b["hash"].lower(), root=b["root"].lower())


def load(path):
    need(
        stat.S_ISREG(path.lstat().st_mode) and path.stat().st_size <= 2048,
        "Use a small regular JSON file.",
    )
    with path.open("rb") as f:
        raw = f.read(2049)
    need(len(raw) <= 2048, "Receipt too large.")
    return validate(json.loads(raw, object_pairs_hook=unique))


def read(root, n):
    need(0 <= n <= MAX, "Invalid height.")
    ipc = root / "node.ipc"
    parent = root.lstat()
    sock = ipc.lstat()
    need(
        stat.S_ISDIR(parent.st_mode)
        and parent.st_uid == os.getuid()
        and not (parent.st_mode & 0o077)
        and stat.S_ISSOCK(sock.st_mode)
        and sock.st_uid == os.getuid(),
        "Expected a private local node.",
    )

    def call(method, *args):
        need(
            method in ("eth_chainId", "eth_blockNumber", "eth_getBlockByNumber"),
            "Unsupported request.",
        )
        req = dict(jsonrpc="2.0", id=1, method=method, params=args)
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(10)
            s.connect(str(ipc))
            s.sendall(json.dumps(req).encode() + b"\n")
            with s.makefile("rb") as f:
                ans = json.loads(f.readline(8388608), object_pairs_hook=unique)
        need(
            type(ans) is dict
            and ans.get("jsonrpc") == "2.0"
            and type(ans.get("id")) is int
            and ans["id"] == 1
            and "error" not in ans
            and ans.get("result") is not None,
            "Local RPC is not ready.",
        )
        return ans["result"]

    def block(height):
        b = call("eth_getBlockByNumber", hex(height), False)
        need(type(b) is dict and b["number"] == hex(height), "Wrong local block.")
        result = dict(
            kind="local-history",
            chainId=CHAIN,
            block=dict(height=height, hash=b["hash"], root=b["stateRoot"]),
        )
        result["block"] = validate(result)
        return result

    need(call("eth_chainId") == hex(CHAIN), "Unexpected local chain.")
    need(int(call("eth_blockNumber"), 16) >= n, "Still syncing to the requested height.")
    need(
        block(0)["block"] == dict(height=0, hash=GENESIS_HASH, root=GENESIS_ROOT),
        "SickB genesis mismatch.",
    )
    point = block(n)
    need(point == block(n), "Block changed. Try again later.")
    return point


def compare(a, b):
    if a["height"] != b["height"]:
        print("DIFFERENT HEIGHTS. Compare both at", min(a["height"], b["height"]))
        return 3
    if a != b:
        print(
            "MISMATCH at",
            a["height"],
            "in",
            " and ".join(k for k in ("hash", "root") if a[k] != b[k]),
        )
        return 2
    print("MATCH at", a["height"], "on SickB 5016. Block hash and state root agree.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("termux", "linux"):
        p = sub.add_parser(name, help="read a specific block from the running local node")
        p.add_argument("height", type=int)
    p = sub.add_parser("compare", help="check two local receipt files")
    p.add_argument("first", type=Path)
    p.add_argument("second", type=Path)
    args = parser.parse_args()
    if args.action == "compare":
        return compare(load(args.first), load(args.second))
    data = read(Path.home() / (".sickb" if args.action == "termux" else ".sickb-herd"), args.height)
    print(json.dumps(data, separators=(",", ":"), sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, TypeError, RecursionError, OverflowError):
        sys.exit("No comparison. Check the local node, height and receipt files.")
