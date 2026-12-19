#!/usr/bin/env python3
"""Recompute 760 SickB header hashes offline. No node, RPC or state execution."""

import argparse
import base64
import hashlib
import json
import re
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
KECCAK_SOURCE = "0b731097a4dfcf33fdaf395ac0bee81c6a6ebff2975590c35ad8cd8d6f3c204f"
RECORD_SOURCE = "e6a1a32db9ccafb50fc6463e75d429049d92ed24a491a1754a76effe8e8da3c0"
PACKED_SHA256 = "669cb272ecc6d0b9cca4f0da3893c91ac3e1422bc81bb5f5f9fba7ec46e2a8b3"
RAW_SIZE = 417761
BLOCK_10 = "0xe1795c3080e517d228eab2b03f00aad9d346c13bff6d37cc614628cae40fe18b"


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(path, limit):
    need(path.is_file() and not path.is_symlink(), "Expected a regular " + path.name)
    with path.open("rb") as f:
        data = f.read(limit + 1)
    need(len(data) <= limit, path.name + " exceeds the size limit.")
    return data


def load_pinned(path, digest):
    """Run only the exact two vendored source files. Never search the import path."""
    source = read(path, 8192)
    need(hashlib.sha256(source).hexdigest() == digest, "Wrong version of " + path.name)
    names = {"__file__": str(path), "__name__": path.stem}
    exec(compile(source, str(path), "exec"), names)
    return names


def ethereum_keccak():
    reference = load_pinned(HERE / "CompactFIPS202.py", KECCAK_SOURCE)["Keccak"]

    def digest(data):
        # Ethereum uses legacy Keccak padding (0x01). SHA3-256 uses 0x06.
        return bytes(reference(1088, 512, data, 0x01, 32))

    need(
        digest(b"").hex()
        == "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470",
        "Keccak-256 self-test failed.",
    )
    return digest


def unpack(encoded):
    packed = base64.b64decode(encoded.replace(b"\n", b""), validate=True)
    need(
        hashlib.sha256(packed).hexdigest() == PACKED_SHA256,
        "Unexpected header archive.",
    )
    decoder = zlib.decompressobj()
    data = decoder.decompress(packed, RAW_SIZE + 1)
    need(
        decoder.eof and not decoder.unused_data and len(data) == RAW_SIZE,
        "Invalid compressed data or length.",
    )
    return data


def header_fields(raw):
    """Read exactly the flat 16-field RLP list used at these heights."""
    # Here every header list uses exactly two bytes for its payload size.
    need(
        496 <= len(raw) < 1024
        and raw[0] == 0xF9
        and int.from_bytes(raw[1:3], "big") == len(raw) - 3,
        "Invalid header list.",
    )
    at = 3
    fields = []
    while at < len(raw):
        tag = raw[at]
        at += 1
        need(tag < 0xC0 and len(fields) < 16, "Unexpected list or extra header field.")
        if tag <= 0x7F:
            fields.append(bytes([tag]))
            continue
        if tag <= 0xB7:
            size = tag - 0x80
            if size == 1:
                need(at < len(raw) and raw[at] >= 128, "Noncanonical single byte.")
        else:
            width = tag - 0xB7
            need(at + width <= len(raw) and raw[at] != 0, "Invalid RLP length.")
            size = int.from_bytes(raw[at : at + width], "big")
            at += width
            need(size >= 56, "Noncanonical string length.")
        need(size <= len(raw) - at, "Truncated field.")
        fields.append(raw[at : at + size])
        at += size
    need(len(fields) == 16, "Wrong header field count.")
    for i, size in (
        (0, 32),
        (1, 32),
        (2, 20),
        (3, 32),
        (4, 32),
        (5, 32),
        (6, 256),
        (12, 32),
        (13, 32),
        (14, 8),
    ):
        need(len(fields[i]) == size, "Wrong field width at index " + str(i))
    for i in (7, 8, 9, 10, 11, 15):
        need(
            len(fields[i]) <= 32 and not fields[i].startswith(b"\0"),
            "Noncanonical integer.",
        )
    return fields


def check(data, digest, trusted_hash=None):
    """Derive every CSV field from RLP. Compare the exact resulting file and its seven digests."""
    if trusted_hash is not None:
        need(
            re.fullmatch(r"0x[0-9a-fA-F]{64}", trusted_hash),
            "Expected one 32-byte 0x hash.",
        )
    rows = bytearray(b"height,parentHash,hash,stateRoot\n")
    pos = 0
    previous = bytes(32)
    for n in range(760):
        need(pos + 2 <= len(data), "Missing header " + str(n))
        size = int.from_bytes(data[pos : pos + 2], "big")
        pos += 2
        need(pos + size <= len(data), "Incomplete header " + str(n))
        raw = data[pos : pos + size]
        pos += size
        fields = header_fields(raw)
        need(int.from_bytes(fields[8], "big") == n, "Wrong height at " + str(n))
        need(fields[0] == previous, "Broken parent at " + str(n))
        current = digest(raw)
        if n == 10:
            need(
                "0x" + current.hex() == BLOCK_10,
                "December 9 block 10 comparison failed.",
            )
        row = f"{n},0x{fields[0].hex()},0x{current.hex()},0x{fields[3].hex()}\n"
        rows.extend(row.encode("ascii"))
        previous = current
    need(pos == len(data), "Extra bytes after header 759.")
    expected = read(HERE.parent / "record-759.csv", 200000)
    need(rows == expected, "Rebuilt CSV differs from record-759.csv.")
    recorded = load_pinned(HERE.parent / "check_record.py", RECORD_SOURCE)
    result = recorded["verify_rows"](bytes(rows))
    if trusted_hash is not None:
        need(
            trusted_hash.lower() == "0x" + previous.hex(),
            "External block 759 hash mismatch.",
        )
    result.update(
        kind="offline-header-check",
        declaredChainId=result.pop("chainId"),
        headerHashesRecomputed=760,
        stateRootsRead=760,
        stateRecomputed=False,
        csvReconstructed=True,
        suppliedHashMatched=None if trusted_hash is None else True,
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--trusted-hash", help="Block 759 hash obtained separately by the operator"
    )
    args = parser.parse_args()
    data = unpack(read(HERE / "headers-759.zlib.b64", 165000))
    result = check(data, ethereum_keccak(), args.trusted_hash)
    print(
        "Headers only. No node started. State roots came from the headers.",
        file=sys.stderr,
    )
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zlib.error) as exc:
        sys.exit("Offline header check failed. " + str(exc))
