#!/usr/bin/env python3
"""Check recorded SickB block links and fingerprints through 759, entirely offline.

Inputs are public fields read from one ARM64 lab node. Prefix digests below
come from the separate x86-64 Nitro replay. No node is launched. No origin,
freshness, consensus or transaction execution is established by this script.
"""

import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("record-759.csv")
SOURCE_SHA256 = "a920a373e6963736793d98414459c84bbd1d8022469d2549b9e16cff5c926b67"
PREFIX = {
    0: "fa03a75fa7c3589d86659bd55d91fadfccbacf9ec765710390f34fb9af4f4001",
    10: "08201bcc4ac532cf6aefb0ba8a4a7f38e3b2130366d74315307f567954a42c09",
    88: "a86e86dbe8f04317a0a9113aeb1a599d82ef39c4d264a2ec70cd2c10aca7d7e0",
    89: "3a2f25607414a1798f0993fd8bbec981893c0c17afd5b60a02acacd6e33c53a0",
    200: "2e2ddcd2325e53c617fb6f3eafe4f2ca08c27a1e60e9cf5296862f35602f973e",
    207: "cb725697778da20d2a4e088bf7ada020767a96c03c2cb769424df3af3bb3c3ea",
    759: "2605e26dece317860ea725cf610165bb951c2d4c7ff6b3fec3670aeaa80a72e3",
}
HEX = re.compile("0x[0-9a-f]{64}")
COLUMNS = ["height", "parentHash", "hash", "stateRoot"]


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify_rows(raw):
    rows = csv.reader(io.StringIO(raw.decode("ascii")), strict=True)
    need(next(rows, None) == COLUMNS, "Invalid column names.")
    parent = "0x" + "0" * 64
    digest = hashlib.sha256()
    seen = 0
    for i, row in enumerate(rows):
        need(i <= 759 and len(row) == 4 and row[0] == str(i), "Unexpected height or row count.")
        _, previous, current, root = row
        need(all(HEX.fullmatch(s) for s in (previous, current, root)), "Malformed fingerprint.")
        need(previous == parent, "Broken parent link at height " + str(i) + ".")
        parent = current
        digest.update(bytes.fromhex(current[2:] + root[2:]))
        if i in PREFIX:
            need(
                digest.hexdigest() == PREFIX[i],
                "Digest disagreement through height " + str(i) + ".",
            )
        seen += 1
    need(seen == 760, "Incomplete record.")
    return {
        "kind": "offline-record-check",
        "chainId": 5016,
        "nodeStarted": False,
        "transactionsReplayed": False,
        "liveReferenceQueried": False,
        "recordedRows": seen,
        "parentLinksChecked": seen - 1,
        "matchingRecordedDigests": len(PREFIX),
        "cumulativeSHA256": digest.hexdigest(),
        "recordedBlock": dict(height=759, hash=current, root=root),
    }


def verify_file(p):
    need(p.is_file() and not p.is_symlink(), "Missing regular record file.")
    with p.open("rb") as f:
        raw = f.read(200001)
    need(
        len(raw) <= 200000 and hashlib.sha256(raw).hexdigest() == SOURCE_SHA256,
        "Unexpected record file digest. Use the matching release.",
    )
    return verify_rows(raw)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit("Usage: python3 -I -B check_record.py")
    try:
        result = verify_file(SOURCE)
    except (csv.Error, ValueError, OSError) as e:
        sys.exit("Offline check failed. " + (str(e) if type(e) is ValueError else type(e).__name__))
    print("Recorded history only. No node ran. No transactions were replayed.", file=sys.stderr)
    print(json.dumps(result, separators=(",", ":")))
