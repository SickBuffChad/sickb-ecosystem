#!/usr/bin/env python3
"""SickB Herd Node. A foreground, read-only Nitro follower for Linux x86-64.

The default command checks local prerequisites without touching the network.
sync and run use public Arbitrum One and SickB data. No wallet, report service,
staking or automatic boot changes. See README.md for trust and resource limits.
"""

import argparse
import base64
import collections
import contextlib
import fcntl
import hashlib
import http.client
import http.server
import json
import logging
import logging.handlers
import os
import platform
import re
import secrets
import shutil
import signal
import socket
import stat
import subprocess as sp
import sys
import tarfile
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

RELEASE = "1.0.1"
HOME = Path.home()
ROOT = HOME / ".sickb-herd"
DATA = ROOT / "data"
SOCK = ROOT / "node.ipc"
RUN = ROOT / "run.lock"
STATE = ROOT / "state.json"
PARENT = "https://arb1.arbitrum.io/rpc"
MIRROR = "https://das.sickb.io/get-by-hash/"
REFERENCE = "https://rpc-mainnet.sickb.io"
DEPLOY = 469493710
GENESIS_PARENT = "0xb2758975685db8a5ca19c05ad2458d26a04bfe0f600666f6d27f60d4f73541d6"
INBOX = "0x7d3a5b12568dd638e339fadf38374bb67916ee41"
ROLLUP = "0x956214230e639d469c4cd161aa22e785a6673c27"
BRIDGE = "0xf3e8589b78755acd2f2c737cb77f9e6f60f0072e"
ANCHORS = {
    0: (
        "0x0e03d8da813ee7c3b0d0c682691176b77c4c5a7a9510dbdb97af7edffe729785",
        "0x1688dbe49e91bfa8bf1cf8719cc67fa74947e5fadd7dfa520ce0b299a8cd2ef3",
    ),
    88: (
        "0x1633b4ef3dc608b1b7d9e620fd51db348a7db17b483554606efd7b425cd2b93d",
        "0xf2e97179465803fe21769668bd5dc1a775ca04c26c77f88f2eecfb99ede26bbe",
    ),
    306978: (
        "0xc14759cc06f2cc0c0d98073f4b0f9dd651e570fd1b38ab12060afd1d04ab24da",
        "0xf5d9b0fefb310f35bb2bfe3aa2288f3c1b517363757f468f6909c74e11d35b07",
    ),
}
VERSION = "v3.10.1-d7f07be"
CONFIG = "d9e3bd43000db9e5aa4ac125d26d6ddff7f20fc7bcd0f4ced8adceb33ce10a6b"

CHAIN = '[\n  {\n    "chain-id": 5016,\n    "parent-chain-id": 42161,\n    "parent-chain-is-arbitrum": true,\n    "chain-name": "SickB Chain",\n    "chain-config": {\n      "chainId": 5016,\n      "homesteadBlock": 0,\n      "daoForkBlock": null,\n      "daoForkSupport": true,\n      "eip150Block": 0,\n      "eip150Hash": "0x0000000000000000000000000000000000000000000000000000000000000000",\n      "eip155Block": 0,\n      "eip158Block": 0,\n      "byzantiumBlock": 0,\n      "constantinopleBlock": 0,\n      "petersburgBlock": 0,\n      "istanbulBlock": 0,\n      "muirGlacierBlock": 0,\n      "berlinBlock": 0,\n      "londonBlock": 0,\n      "clique": { "period": 0, "epoch": 0 },\n      "arbitrum": {\n        "EnableArbOS": true,\n        "AllowDebugPrecompiles": false,\n        "DataAvailabilityCommittee": true,\n        "InitialArbOSVersion": 32,\n        "InitialChainOwner": "0xc537F5856084ffbB1447059F84eFd7D6102e1918",\n        "GenesisBlockNum": 0,\n        "MaxCodeSize": 24576,\n        "MaxInitCodeSize": 49152\n      }\n    },\n    "rollup": {\n      "bridge": "0xF3e8589b78755ACD2F2C737CB77f9E6f60f0072e",\n      "inbox": "0xd7A495A370d91D8e2BE34618DF0B684864d8e992",\n      "sequencer-inbox": "0x7d3a5b12568dd638e339FADf38374BB67916eE41",\n      "rollup": "0x956214230e639d469c4cd161AA22e785a6673c27",\n      "validator-wallet-creator": "0xB7FE37712e46F28C8f22Ec4bAA33A09fb8B52BD0",\n      "deployed-at": 469493710\n    }\n  }\n]\n'
WASM = "0xc2c02df561d4afaf9a1d6785f70098ec3874765c638e3cb6dbe8d3c83333e14c"

BIN = ROOT / "runtime" / VERSION
LOG = logging.getLogger("sickb")
STOP = threading.Event()
RESERVE = 2 * 1024**3


class LocalError(RuntimeError):
    pass


class RemoteError(RuntimeError):
    pass


def require(ok, why):
    if not ok:
        raise LocalError(why)


def check(ok, why):
    if not ok:
        raise RemoteError(why)


def compact(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def local(method, *args, timeout=6):
    require(
        method in ("eth_chainId", "eth_blockNumber", "eth_getBlockByNumber", "eth_syncing"),
        "Local read not allowed",
    )
    x = {"jsonrpc": "2.0", "method": method, "params": args, "id": 1}
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        s.connect(str(SOCK))
        s.sendall(compact(x).encode() + b"\n")
        with s.makefile("rb") as f:
            r = json.loads(f.readline(8388608))
    check("result" in r and r.get("id") == 1, "Local RPC starting or busy")
    return r["result"]


def nitro_cmd(base):
    return [
        str(BIN / "nitro"),
        "--chain.name=SickB Chain",
        "--chain.info-files=" + str(ROOT / "chain.json"),
        "--validation.wasm.allowed-wasm-module-roots=" + WASM,
        "--parent-chain.connection.url=" + base,
        "--parent-chain.id=42161",
        "--persistent.chain=" + str(DATA),
        "--persistent.global-config=" + str(ROOT / "cfg"),
        "--persistent.handles=128",
        "--node.sequencer=false",
        "--node.batch-poster.enable=false",
        "--node.staker.enable=false",
        "--node.delayed-sequencer.enable=false",
        "--node.feed.output.enable=false",
        "--node.block-validator.enable=false",
        "--node.da.anytrust.enable=true",
        "--node.da.anytrust.rest-aggregator.enable=true",
        "--node.da.anytrust.rest-aggregator.urls=" + base,
        "--execution.sequencer.enable=false",
        "--execution.forwarding-target=null",
        # Shorter than Nitro’s one-hour processing-time default for interrupted syncs.
        "--execution.caching.trie-time-limit=2m",
        "--execution.caching.database-cache=192",
        "--execution.caching.snapshot-cache=64",
        "--execution.caching.trie-clean-cache=64",
        "--execution.caching.trie-dirty-cache=96",
        "--node.inbox-reader.default-blocks-to-read=250000",
        "--node.inbox-reader.max-blocks-to-read=250000",
        "--node.parent-chain-reader.poll-only=true",
        "--node.parent-chain-reader.poll-interval=30s",
        "--node.parent-chain-reader.poll-timeout=35s",
        "--http.addr=",
        "--auth.addr=",
        "--ipc.path=" + str(SOCK),
        "--ws.addr=",
        "--metrics=false",
    ]


def node_env():
    return dict(HOME=str(ROOT), TMPDIR=str(ROOT / "tmp"), GOMAXPROCS="2", GOMEMLIMIT="1500MiB")


# Only requests from the private Nitro process are served. No user-facing RPC.
class RefuseRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RemoteError("Refused a redirected data request")


PUBLIC_READS = frozenset(
    (
        "eth_getBlockByNumber",
        "eth_getBlockByHash",
        "eth_getTransactionByBlockHashAndIndex",
        "eth_getTransactionByHash",
        "eth_getTransactionReceipt",
        "eth_getTransactionByBlockNumberAndIndex",
        "eth_chainId",
        "eth_blockNumber",
        "eth_getLogs",
        "eth_getCode",
        "eth_config",
        "eth_call",
        "eth_getStorageAt",
    )
)
HEX32 = re.compile(r"0x[a-f0-9]{64}", re.I)
ADDRESS = re.compile(r"0x[a-f0-9]{40}", re.I)


def http_status(error):
    # urllib can report a proxy CONNECT refusal as URLError(OSError(...)).
    # Keep the numeric code only. Never echo URLs, tokens or proxy messages.
    if isinstance(error, urllib.error.HTTPError):
        return error.code
    reason = getattr(error, "reason", error)
    found = re.search(
        r"(?i)(?:tunnel connection failed:\s*|HTTP(?: error)?[\s:/]+)([1-5][0-9]{2})\b", str(reason)
    )
    return int(found.group(1)) if found else None


def denied(host, code):
    return f"Access to {host} was denied (HTTP {code}). Use a network approved for this host. No receipt."


class Network:
    """Fixed HTTPS upstreams. Pace reads and back off per endpoint on errors."""

    def __init__(self):
        self.open = urllib.request.build_opener(RefuseRedirect()).open
        self.locks = {u: threading.Lock() for u in (PARENT, REFERENCE, MIRROR)}
        self.times = collections.defaultdict(float)
        self.retry = collections.defaultdict(float)
        self.stats = collections.Counter()
        self.ratelog = {}
        self.last_problem = ""
        self.problem_time = 0
        self.das_ok = 0
        self.last_parent = 0
        self.bytes = 0
        self.memo = collections.OrderedDict()
        self.weight = 0
        self.guard = threading.RLock()
        self.blocked = None

    def problem(self, text):
        now = time.time()
        with self.guard:
            self.last_problem = text[:140]
            self.problem_time = now
            if now - self.ratelog.get(text, 0) > 90:
                LOG.warning("Network: %s", self.last_problem)
                if len(self.ratelog) > 128:
                    self.ratelog.clear()
                self.ratelog[text] = now

    def check_access(self, source, error):
        code = http_status(error)
        if code in (401, 403, 407):
            self.blocked = denied(urlsplit(source).hostname, code)
            raise LocalError(self.blocked) from None

    def request(self, source, method, p):
        if self.blocked:
            raise LocalError(self.blocked)
        if source == MIRROR:
            check(method == "das" and re.fullmatch("[a-f0-9]{64}", p), "Invalid DAS hash")
            url = source + p
            body = None
        else:
            check(
                (source == PARENT and method in PUBLIC_READS)
                or (source == REFERENCE and method in ("eth_chainId", "eth_getBlockByNumber")),
                "RPC denied",
            )
            url = source
            body = compact(dict(id=1, jsonrpc="2.0", method=method, params=p)).encode()
        hdr = {
            "User-Agent": "SickB-Herd-Linux/" + RELEASE,
            "Accept-Encoding": "identity",
            "Content-Type": "application/json",
        }
        req = urllib.request.Request(url, body, headers=hdr)
        label = {PARENT: "Arbitrum One", MIRROR: "AnyTrust mirror", REFERENCE: "SickB reference"}[
            source
        ]
        with self.locks[source]:
            if self.retry[source] > time.monotonic():
                raise RemoteError(label + " cooling down")
            if STOP.wait(max(0, self.times[source] + 0.26 - time.monotonic())):
                raise RemoteError("Stopping")
            self.times[source] = time.monotonic()
            self.stats[method] += 1
            limit = 4 * 1024**2 if source == MIRROR else 12 * 1024**2
            try:
                with self.open(req, timeout=16) as r:
                    check(r.status == 200 and r.geturl() == url, label + " unexpected response")
                    data = r.read(limit + 1)
                self.bytes += len(data)
                check(len(data) <= limit, label + " response too large")
                ans = json.loads(data)
            except urllib.error.HTTPError as exc:
                self.check_access(source, exc)
                if exc.code in (429, 503):
                    delay = exc.headers.get("Retry-After", "")
                    delay = (
                        max(30, min(900, int(delay))) if delay.isdigit() and len(delay) < 8 else 60
                    )
                    self.retry[source] = time.monotonic() + delay
                raise RemoteError(label + " HTTP " + str(exc.code)) from None
            except (ValueError, OSError, EOFError, http.client.HTTPException) as exc:
                self.check_access(source, exc)
                self.retry[source] = time.monotonic() + 4
                raise RemoteError(label + " unavailable over HTTPS") from None
        check(isinstance(ans, dict), label + " invalid reply")
        if source == MIRROR:
            check(isinstance(ans.get("data"), str), "Mirror returned no data")
            try:
                raw = base64.b64decode(ans["data"], validate=True)
            except (ValueError, TypeError):
                raise RemoteError("Mirror rejected bad encoding") from None
            check(0 < len(raw) <= 3 * 1024**2, "Mirror size error")
            self.das_ok += 1
            return {"data": ans["data"]}
        check(ans.get("id") == 1 and ans.get("jsonrpc") == "2.0", label + " invalid RPC envelope")
        if "error" in ans:
            err = ans["error"] if isinstance(ans["error"], dict) else {}
            code = err.get("code")
            detail = str(err.get("message", "")).lower()
            if code in (-32005, 429) or "rate limit" in detail or "too many requests" in detail:
                self.retry[source] = time.monotonic() + 60
                raise RemoteError(label + " throttled")
            if method == "eth_getLogs" and (
                "range" in detail
                or "query spans" in detail
                or "too many results" in detail
                or "more than" in detail
            ):
                raise RangeLimit("Provider log range limit")
            raise RemoteError(label + " " + method + " error " + str(code)[:10])
        check("result" in ans, label + " missing result")
        v = ans["result"]
        if method == "eth_chainId":
            check(
                isinstance(v, str)
                and re.fullmatch(r"0[xX][0-9a-fA-F]{1,64}", v)
                and int(v, 16) == (42161 if source == PARENT else 5016),
                label + " chain ID mismatch",
            )
        # The reader watchdog measures elapsed time on the monotonic clock.
        if source == PARENT:
            self.last_parent = time.monotonic()
        return v

    def remember(self, k, ttl, fetch):
        with self.guard:
            now = time.monotonic()
            if k in self.memo:
                until, val, size = self.memo.pop(k)
                if until > now:
                    self.memo[k] = (until, val, size)
                    return val
                self.weight -= size
        v = fetch()
        if v is None:
            return None
        size = len(compact(v)) + len(k)
        if size < 2 * 1024**2:
            with self.guard:
                if k in self.memo:
                    self.weight -= self.memo.pop(k)[2]
                while self.memo and (len(self.memo) >= 384 or self.weight + size > 12 * 1024**2):
                    self.weight -= self.memo.popitem(last=False)[1][2]
                self.memo[k] = (time.monotonic() + ttl, v, size)
                self.weight += size
        return v

    def parent(self, m, p):
        check(m in PUBLIC_READS and isinstance(p, list), "Restricted method")
        if m == "eth_call":
            check(
                isinstance(p[0], dict)
                and str(p[0].get("to", "")).lower() in (INBOX, ROLLUP, BRIDGE),
                "Contract read denied",
            )
        if m == "eth_getLogs":
            return self.logs(p[0])
        if m == "eth_getBlockByNumber":
            check(p[1] is False, "Only block header queries supported")

        def go():
            return self.request(PARENT, m, p)

        if m in ("eth_getTransactionByBlockHashAndIndex", "eth_getBlockByHash"):
            return self.remember(compact([m, p]), 300, go)
        if m in ("eth_getBlockByNumber", "eth_getCode", "eth_config", "eth_chainId"):
            return self.remember(compact([m, p]), 15, go)
        return go()

    def logs(self, q):
        addr = q.get("address")
        addr = [addr] if isinstance(addr, str) else addr
        check(
            isinstance(addr, list)
            and 0 < len(addr) <= 64
            and all(ADDRESS.fullmatch(x) for x in addr),
            "Invalid contract filter",
        )
        aa = {x.lower() for x in addr}
        check(isinstance(q.get("topics"), list) and q["topics"], "Missing event filter")
        # Number-based requests also work for some old blocks for which the public
        # RPC cannot look up logs by hash. Enforce the requested hash on every log.
        if "blockHash" in q:
            bh = q["blockHash"].lower()
            check(HEX32.fullmatch(bh), "Invalid log block hash")
            if bh == GENESIS_PARENT:
                n = DEPLOY
            else:
                h = self.parent("eth_getBlockByHash", [bh, False])
                check(h and h.get("hash") == bh, "No verified header for log filter")
                n = int(h["number"], 16)
            b = dict(q, fromBlock=hex(n), toBlock=hex(n))
            del b["blockHash"]
            items = self.logs(b)
            check(all(e["blockHash"] == bh for e in items), "Reorg during log read")
            if bh == GENESIS_PARENT:
                check(items, "Genesis input unavailable")
            return items
        lo, hi = int(q["fromBlock"], 16), int(q["toBlock"], 16)
        check(0 <= lo <= hi and hi - lo <= 500000, "Unexpected inbox window")

        def split():
            mid = (lo + hi) // 2
            return self.logs(dict(q, toBlock=hex(mid))) + self.logs(dict(q, fromBlock=hex(mid + 1)))

        if hi - lo >= 90000 and (
            len(addr) > 1
            or len(q["topics"]) > 1
            or (isinstance(q["topics"][0], list) and len(q["topics"][0]) > 1)
        ):
            return split()
        try:
            rows = self.request(PARENT, "eth_getLogs", [q])
        except RangeLimit:
            if hi - lo <= 100:
                raise
            return split()
        check(isinstance(rows, list), "Invalid parent log response")
        for e in rows:
            check(
                e["address"].lower() in aa
                and e.get("removed") is False
                and lo <= int(e["blockNumber"], 16) <= hi
                and HEX32.fullmatch(e["blockHash"]),
                "Invalid parent event",
            )
        return rows

    def das(self, name):
        check(re.fullmatch("[a-f0-9]{64}", name), "Invalid DAS request")
        # Nitro checks payload commitments and certificate data, including during catch-up.
        return self.remember("da:" + name, 60, lambda: self.request(MIRROR, "das", name))


class RangeLimit(RemoteError):
    pass


class RelayHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def answer(self, obj, code=200):
        data = compact(obj).encode()
        try:
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            pass

    def one(self, req):
        r = {"jsonrpc": "2.0", "id": req.get("id")}
        try:
            r["result"] = self.server.net.parent(req["method"], req.get("params") or [])
        except Exception as exc:
            note = str(exc) if isinstance(exc, RemoteError) else "Parent read " + type(exc).__name__
            self.server.net.problem(note)
            r["error"] = {"code": -32000, "message": note}
        return r

    def do_POST(self):
        if self.path != self.server.route:
            return self.send_error(404)
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 262144:
                return self.send_error(400)
            q = json.loads(self.rfile.read(size))
            if isinstance(q, list) and len(q) > 32:
                return self.send_error(400)
            self.answer([self.one(v) for v in q] if isinstance(q, list) else self.one(q))
        except (KeyError, ValueError, OSError, TypeError, AttributeError):
            self.send_error(400)

    def do_GET(self):
        if not self.path.startswith(self.server.route + "/"):
            return self.send_error(404)
        suffix = self.path[len(self.server.route) :]
        if suffix == "/health":
            return self.answer({})
        if not re.fullmatch("/get-by-hash/[a-f0-9]{64}", suffix):
            return self.send_error(404)
        try:
            self.answer(self.server.net.das(suffix.split("/")[-1]))
        except Exception as exc:
            self.server.net.problem(str(exc) if isinstance(exc, RemoteError) else "DAS unavailable")
            self.answer({"error": "DAS unavailable"}, 503)


@contextlib.contextmanager
def relay(network):
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), RelayHandler) as srv:
        srv.net = network
        srv.route = "/" + secrets.token_hex(24)
        worker = threading.Thread(target=srv.serve_forever, daemon=True)
        worker.start()
        try:
            yield "http://127.0.0.1:" + str(srv.server_port) + srv.route
        finally:
            srv.shutdown()
            worker.join(5)


IMAGE = "offchainlabs/nitro-node"
TAG = "v3.10.1-d7f07be"
INDEX = "0c0073bd312a2d14fbc6482056c07e9b66d4600ee2f01ab9f5e12e2190bb4317"
MANIFEST = "728f936b5d4674cda575261f37d76d0bf5bcc62c8f8c4795f28bb52a45b5967e"
LAYER = "1886fa075b7393f1fd3bbe3eb75fb7c6c3609b19895b07873c097f8d2a9b8bde"
NITRO = "7244e3e69331bd146d3303e3ec4649d221782fd8c2d0fb6b0cda3201a5248ea3"
LAYER_BYTES = 104059928
NITRO_BYTES = 177772944
BLOB = "https://registry-1.docker.io/v2/" + IMAGE + "/blobs/sha256:" + LAYER
TOKEN = (
    "https://auth.docker.io/token?service=registry.docker.io&scope=repository:" + IMAGE + ":pull"
)


class TLSRedirect(urllib.request.HTTPRedirectHandler):
    next_host = None

    def redirect_request(self, request, fp, code, msg, headers, newurl):
        parts = urlsplit(newurl)
        require(
            parts.scheme == "https"
            and parts.hostname
            and not parts.username
            and not parts.password
            and parts.port in (None, 443),
            "Unexpected redirect.",
        )
        self.next_host = (
            parts.hostname
            if re.fullmatch(r"[a-zA-Z0-9.-]{1,253}", parts.hostname)
            else "Docker delivery host"
        )
        redirected = super().redirect_request(request, fp, code, msg, headers, newurl)
        if redirected:
            redirected.remove_header("Authorization")
        return redirected


def fetch():
    redirects = TLSRedirect()
    client = urllib.request.build_opener(redirects)
    host = "auth.docker.io"
    try:
        with client.open(TOKEN, timeout=25) as reply:
            require(reply.status == 200, "Missing anonymous Docker Hub token.")
            token = json.loads(reply.read(16384))["token"]
        require(re.fullmatch("[a-zA-Z0-9._=-]+", token), "Unexpected token.")
        request = urllib.request.Request(BLOB)
        request.add_unredirected_header("Authorization", "Bearer " + token)
        host = "registry-1.docker.io"
        redirects.next_host = None
        return client.open(request, timeout=90)
    except (OSError, http.client.HTTPException) as exc:
        name = redirects.next_host or host
        code = http_status(exc)
        if code in (401, 403, 407):
            reason = denied(name, code)
        else:
            detail = f"HTTP {code}" if code else "HTTPS connection failed"
            reason = f"{name} ({detail}). Check approved network access. No receipt."
        raise LocalError("Nitro download failed. " + reason + " Nitro did not start.") from None


def copy_checked(src, dst, size, digest):
    total = 0
    result = hashlib.sha256()
    while True:
        buf = src.read(min(1024 * 1024, size + 1 - total))
        if not buf:
            break
        total += len(buf)
        require(total <= size, "Larger file than expected.")
        result.update(buf)
        if dst is not None:
            dst.write(buf)
    require(total == size and result.hexdigest() == digest, "Size or SHA-256 mismatch.")


def write_file(path, payload, mode=0o600, durable=True):
    if isinstance(payload, str):
        payload = payload.encode()
    require(not path.is_symlink(), "Will not replace a symbolic link: " + path.name)
    temp = path.parent / (".pending-" + secrets.token_hex(8))
    try:
        with temp.open("xb") as fp:
            fp.write(payload)
            fp.flush()
            os.fchmod(fp.fileno(), mode)
            if durable:
                os.fsync(fp.fileno())
        os.replace(temp, path)
        if durable:
            d = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(d)
            finally:
                os.close(d)
    finally:
        temp.unlink(missing_ok=True)


def hash_file(path):
    value = hashlib.sha256()
    with path.open("rb") as inp:
        for b in iter(lambda: inp.read(1024**2), b""):
            value.update(b)
    return value.hexdigest()


OWNER = ROOT / ".owner"
MARKER = "SickB Herd Node | Linux | 5016 | v1"
PAUSED = ROOT / "paused"
MAX_NUMBER = 9007199254740991


def private(path, kind):
    item = path.lstat()
    require(
        kind(item.st_mode) and item.st_uid == os.getuid() and not item.st_mode & 0o077,
        "Expected private files owned by the current user. Check " + path.name + ".",
    )


def host():
    require(sys.version_info >= (3, 10), "Python 3.10 or newer required.")
    require(
        sys.platform == "linux" and platform.machine() == "x86_64" and sys.maxsize > 2**32,
        "This runner requires 64-bit Linux on x86-64.",
    )
    require(
        platform.libc_ver()[0] == "glibc",
        "Use a glibc-based distribution such as Debian or Ubuntu.",
    )
    require(os.getuid() != 0, "Use a regular non-root Linux account.")
    require(
        HOME.is_absolute() and HOME.is_dir() and len(os.fsencode(SOCK)) < 106,
        "Choose a shorter, existing Linux home for the private socket.",
    )


def validate_root():
    private(ROOT, stat.S_ISDIR)
    private(OWNER, stat.S_ISREG)
    require(OWNER.read_text() == MARKER, "Unrecognized data directory. No changes made.")
    for d in [DATA, ROOT / "tmp", ROOT / "cfg", ROOT / "logs", ROOT / "runtime", BIN]:
        if d.is_symlink() or d.exists():
            private(d, stat.S_ISDIR)
    for f in (ROOT / "chain.json", RUN, PAUSED, STATE):
        if f.is_symlink() or f.exists():
            private(f, stat.S_ISREG)


def initialize():
    if not ROOT.is_symlink() and not ROOT.exists():
        ROOT.mkdir(mode=0o700)
        write_file(OWNER, MARKER)
    validate_root()
    for d in (DATA, ROOT / "tmp", ROOT / "cfg", ROOT / "logs", ROOT / "runtime"):
        d.mkdir(exist_ok=True, mode=0o700)


def preflight():
    free = shutil.disk_usage(HOME).free
    installed = False
    if ROOT.is_symlink() or ROOT.exists():
        validate_root()
        if BIN.exists():
            verify_files()
            installed = True
    require(
        free > RESERVE + (0 if installed else 512 * 1024**2),
        "Keep more than 2.5 GiB free before the first run and additional space for growth.",
    )
    print(
        compact(
            dict(
                localPrerequisitesMet=True,
                platform="linux/amd64",
                chainId=5016,
                parentId=42161,
                freeMiB=free // 1024**2,
                binaryVerified=installed,
                networkTested=False,
                downloadHosts=[]
                if installed
                else [
                    "auth.docker.io",
                    "registry-1.docker.io",
                    "Docker HTTPS delivery host (varies)",
                ],
                syncHosts=[urlsplit(u).hostname for u in (PARENT, MIRROR, REFERENCE)],
                version=VERSION,
                binarySHA256=NITRO,
            )
        )
    )


def verify_files():
    binary = BIN / "nitro"
    private(BIN, stat.S_ISDIR)
    private(binary, stat.S_ISREG)
    require(
        os.access(binary, os.X_OK)
        and binary.stat().st_size == NITRO_BYTES
        and hash_file(binary) == NITRO,
        "Nitro integrity check failed. No data removed.",
    )
    require(sha(CHAIN.encode()) == CONFIG and TAG == VERSION, "Invalid embedded chain settings.")


def prepare():
    require(
        shutil.disk_usage(ROOT).free > RESERVE + (0 if BIN.exists() else 512 * 1024**2),
        "Low free space. Restore at least 2.5 GiB plus room to grow.",
    )
    require(sha(CHAIN.encode()) == CONFIG and TAG == VERSION, "Invalid embedded settings.")
    chain_file = ROOT / "chain.json"
    if chain_file.exists():
        require(hash_file(chain_file) == CONFIG, "The chain file changed. No data removed.")
    else:
        write_file(chain_file, CHAIN)
    if not BIN.exists():
        print(
            "Fetching the pinned 104 MB Linux layer from Docker Hub.", file=sys.stderr, flush=True
        )
        with tempfile.TemporaryDirectory(dir=BIN.parent) as directory:
            scratch = Path(directory)
            blob = scratch / "layer"
            with fetch() as src, blob.open("xb") as dst:
                copy_checked(src, dst, LAYER_BYTES, LAYER)
            stage = scratch / "verified"
            stage.mkdir(mode=0o700)
            binary = stage / "nitro"
            with tarfile.open(blob, "r:gz") as archive:
                member = archive.getmember("usr/local/bin/nitro")
                require(member.isreg() and member.size == NITRO_BYTES, "Unexpected archive member.")
                with archive.extractfile(member) as src, binary.open("xb") as dst:
                    copy_checked(src, dst, NITRO_BYTES, NITRO)
                    dst.flush()
                    os.fsync(dst.fileno())
            binary.chmod(0o700)
            stage.rename(BIN)
    verify_files()
    v = sp.check_output(
        [str(BIN / "nitro"), "--version"], cwd=ROOT, env=node_env(), timeout=35, stderr=sp.STDOUT
    )
    require(VERSION in v.decode(errors="replace"), "Unexpected Nitro build.")


def state_read():
    try:
        return json.loads(STATE.read_bytes())
    except (OSError, ValueError):
        return {}


def state_write(d):
    write_file(STATE, compact(dict(d, updated=int(time.time()))), durable=False)


def chain_pair(h):
    b = local("eth_getBlockByNumber", hex(h), False)
    check(b and int(b["number"], 16) == h, "Local block not ready")
    return b["hash"], b["stateRoot"]


def anchored(h, done):
    require(
        int(local("eth_chainId"), 16) == 5016, "Local chain is not SickB 5016. Check configuration."
    )
    for n, pin in ANCHORS.items():
        if n <= h and n not in done:
            require(
                chain_pair(n) == pin,
                "Local block or state root differs at checkpoint "
                + str(n)
                + ". Check status before restarting.",
            )
            done.add(n)
            LOG.info("Verified local SickB checkpoint %s", n)


class Progress:
    def __init__(self, net):
        prev = state_read()
        self.data = {
            "started": int(time.time()),
            "phase": "Starting Nitro",
            "height": prev.get("height"),
            "live": False,
            "verified": False,
        }
        self.done = set()
        self.net = net
        self.next_check = 0
        self.next_save = 0
        self.last_tick = 0
        self.ref = {}
        self.lock = threading.Lock()
        self.active = False
        self.last_height = None
        self.last_progress = time.monotonic()
        self.last_readable = self.last_progress
        self.was_behind = True
        self.first_tip = False

    def save(self, phase=None, force=False):
        if phase:
            self.data["phase"] = phase
        now = time.monotonic()
        if not force and now < self.next_save:
            return
        self.next_save = now + 12
        self.data.update(free=shutil.disk_usage(ROOT).free, das=self.net.das_ok, rx=self.net.bytes)
        if time.time() - self.net.problem_time < 150:
            self.data["notice"] = self.net.last_problem
        else:
            self.data.pop("notice", None)
        state_write(self.data)

    def remote(self):
        try:
            self.net.request(REFERENCE, "eth_chainId", [])
            b = self.net.request(REFERENCE, "eth_getBlockByNumber", ["safe", False])
            check(
                b and HEX32.fullmatch(b["hash"]) and HEX32.fullmatch(b["stateRoot"]),
                "Reference block unavailable",
            )
            val = {
                "height": int(b["number"], 16),
                "hash": b["hash"],
                "root": b["stateRoot"],
                "time": int(time.time()),
            }
            check(val["height"] >= 306978, "Reference behind historical checkpoint")
        except Exception:
            val = {"error": True}
        with self.lock:
            self.ref = val
            self.active = False

    def tick(self):
        now = time.monotonic()
        if now < self.last_tick + 5:
            return
        self.last_tick = now
        with self.lock:
            ref = self.ref
            if now >= self.next_check and not self.active:
                self.active = True
                self.next_check = now + (240 if self.was_behind else 120)
                threading.Thread(target=self.remote, daemon=True).start()
        self.data["verified"] = False
        self.data["live"] = False
        self.data.pop("comparison", None)
        try:
            h = int(local("eth_blockNumber"), 16)
            anchored(h, self.done)
            sync = local("eth_syncing")
            self.last_readable = time.monotonic()
            if h != self.last_height:
                self.last_height = h
                self.last_progress = now
                self.data["advanced"] = int(time.time())
            self.data.update(
                height=h, live=True, checkpoint=max(self.done), nitro_sync=sync is not False
            )
            if not ref or ref.get("error") or time.time() - ref.get("time", 0) > 600:
                self.data.pop("safe", None)
                self.data.pop("safe_read", None)
                phase = "Running. Reference unavailable" if ref else "Checking reference"
            else:
                goal = ref["height"]
                self.data.update(safe=goal, safe_read=ref["time"])
                if h < goal:
                    self.was_behind = True
                    phase = "Catching up"
                else:
                    if self.was_behind:
                        self.next_check = now
                    self.was_behind = False
                    pair = chain_pair(goal)
                    if pair == (ref["hash"], ref["root"]):
                        self.data["verified"] = True
                        phase = (
                            "Safe block matches. Nitro is syncing"
                            if sync is not False
                            else "Following posted batches"
                        )
                        if not self.first_tip:
                            LOG.info("Local hash and state root match reported safe block %d", goal)
                            self.first_tip = True
                    else:
                        phase = "Reference differs. Check both sources"
                        self.data["comparison"] = (
                            "Check the public safe block before relying on this node."
                        )
                        self.next_check = min(self.next_check, now + 60)
            if h < self.data.get("safe", 0) and now - self.last_progress > 600:
                phase = "Catching up slowly. Check connection and logs"
        except LocalError:
            raise
        except Exception as exc:
            phase = (
                "Waiting for local IPC"
                if now - self.last_readable < 180
                else "Waiting for Nitro. Check status"
            )
            if now - self.last_readable > 180:
                LOG.warning("IPC still not ready (%s)", type(exc).__name__)
        self.save(phase, force=self.data.get("phase") != phase)


def age(t):
    n = max(0, int(time.time() - t))
    if n < 60:
        return str(n) + "s ago"
    if n < 3600:
        return str(n // 60) + "m ago"
    return str(n // 3600) + "h ago"


def status():
    d = state_read()
    live = running()
    if PAUSED.exists():
        label = "Stopping" if live else "Paused"
    elif not live:
        label = "Offline"
    elif time.time() - d.get("updated", 0) > 120:
        label = "Waiting for a fresh status update"
    else:
        label = d.get("phase", "Starting")
    print("SickB 5016  |  " + label)
    h = d.get("height")
    if live and not PAUSED.exists() and d.get("live") and time.time() - d.get("updated", 0) < 100:
        try:
            current = int(local("eth_blockNumber", timeout=2), 16)
            if h != current:
                h = current
                if current < d.get("safe", 0):
                    d["verified"] = False
        except (OSError, ValueError, RemoteError):
            d["live"] = False
    if h is not None:
        fresh = live and d.get("live") and time.time() - d.get("updated", 0) < 120
        print(("Local block  " if fresh else "Last observed block  ") + format(h, ","))
        if fresh and "safe" in d:
            target = d["safe"]
            print("Reported safe block  " + format(target, ",") + "  (" + age(d["safe_read"]) + ")")
            if h < target:
                print("Gap  " + format(target - h, ",") + " blocks")
            elif d.get("verified"):
                print("MATCH  Block hash and state root at " + format(target, ","))
        if fresh and d.get("comparison"):
            print(d["comparison"])
        if "checkpoint" in d:
            print("Last pinned checkpoint matched  " + format(d["checkpoint"], ","))
    if live and d.get("notice"):
        print("Recent network issue  " + d["notice"])
    if PAUSED.exists():
        try:
            print(PAUSED.read_text().strip())
        except OSError:
            pass
    if not live:
        print("Resume with python3 -I -B sickb.py run")
    if live and d.get("updated"):
        print(
            "Updated "
            + age(d["updated"])
            + "  |  Data downloads this session  "
            + str(d.get("das", 0))
        )
    print("Free space  %.1f GiB" % (shutil.disk_usage(ROOT).free / 1024**3))


def verify_now():
    require(running(), "Start the node with python3 -I -B sickb.py run first.")
    height = int(local("eth_blockNumber"), 16)
    anchored(height, set())
    net = Network()
    net.request(REFERENCE, "eth_chainId", [])
    safe = net.request(REFERENCE, "eth_getBlockByNumber", ["safe", False])
    check(safe, "RPC did not return a safe block.")
    goal = int(safe["number"], 16)
    check(goal >= 306978, "Public safe block is unexpectedly old.")
    i = min(height, goal)
    b = safe if goal == i else net.request(REFERENCE, "eth_getBlockByNumber", [hex(i), False])
    check(b and int(b["number"], 16) == i, "Reference block missing.")
    pair = chain_pair(i)
    print("Local", height, "| Reported safe", goal, "| Compared", i)
    print("Local hash", pair[0])
    print("Local root", pair[1])
    require(
        pair == (b["hash"], b["stateRoot"]),
        "Block hash or state root differs from the public reference.",
    )
    print(
        "MATCH  Hash and state root at the safe block."
        if goal == i
        else "MATCH  Still syncing to the safe block."
    )


def lockfile(path, wait=0):
    require(not path.is_symlink(), "Invalid node lock")
    handle = path.open("a+b")
    end = time.monotonic() + wait
    while True:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return handle
        except BlockingIOError:
            if time.monotonic() >= end:
                handle.close()
                return None
            time.sleep(0.1)


def running():
    if not RUN.exists():
        return False
    f = lockfile(RUN)
    if f is None:
        return True
    f.close()
    return False


def file_log(log, name, limit):
    log.setLevel(logging.INFO)
    h = logging.handlers.RotatingFileHandler(
        ROOT / "logs" / name, maxBytes=limit, backupCount=2, encoding="utf-8"
    )
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%Y-%m-%d %H:%M:%S"))
    log.addHandler(h)
    log.propagate = False


def pipe_log(stream, log, saved):
    # Do not keep URLs, route tokens, peer IDs, or bulky per-message output.
    with stream:
        while True:
            line = stream.readline(8192)
            if not line:
                return
            t = line.decode(errors="replace").strip()
            for msg, tag, kw in [
                ("Writing cached state to disk", "saved", "block"),
                ("Loaded most recent local block", "loaded", "number"),
            ]:
                if msg in t:
                    match = re.search(kw + r"=([0-9,]+)", t)
                    if match:
                        n = int(match.group(1).replace(",", ""))
                        saved[tag] = max(n, saved.get(tag, 0))
            if (
                "Reading message result remotely" in t
                or "created block " in t
                or "rpc response" in t
                or "Started P2P networking" in t
                or "New local node record" in t
            ):
                continue
            if t.startswith("INFO") and not any(
                s in t
                for s in (
                    "Genesis assertion",
                    "Writing cached state",
                    "Loaded most recent",
                    "shutting down",
                    "Blockchain stopped",
                    "IPC endpoint",
                    "Initializing",
                    "Chain ID",
                    "State scheme",
                )
            ):
                continue
            t = re.sub(r'(?:https?|wss?)://[^\s"\\]+', "[endpoint]", t)
            t = re.sub(r"[\x00-\x1f\x7f-\x9f]", " ", t)
            log.info("%s", t[:600])


def stopping():
    return STOP.is_set() or PAUSED.exists()


def wait_ready(seconds):
    until = time.monotonic() + seconds
    while not stopping() and time.monotonic() < until:
        STOP.wait(min(1, max(0, until - time.monotonic())))


# A controller interrupted by the host must not leave an unserved Nitro process.
# When available, ask the kernel to send this child SIGINT on parent loss.
# The guard is a separate Python process which execs Nitro, never a preexec_fn.
GUARD = """import os,signal,sys
try:
    import ctypes
    lib=ctypes.CDLL(None)
    if lib.prctl(1,int(signal.SIGINT),0,0,0)!=0:raise OSError()
except (ImportError,OSError,AttributeError):
    print('Parent-death notification unavailable on this system.', file=sys.stderr,flush=True)
if os.getppid()!=int(sys.argv[1]):sys.exit(2)
os.execve(sys.argv[3],sys.argv[3:],__import__('json').loads(sys.argv[2]))
"""


def stop_child(proc):
    if proc.poll() is not None:
        return
    try:
        proc.send_signal(signal.SIGINT)
    except ProcessLookupError:
        return
    try:
        proc.wait(timeout=120)
    except sp.TimeoutExpired:
        LOG.warning("Nitro still shutting down after 120 seconds. Waiting for database writes.")
        proc.wait()


def cycle(net, progress, nlog, observe):
    with relay(net) as base:
        args = nitro_cmd(base)
        command = [
            sys.executable,
            "-I",
            "-B",
            "-c",
            GUARD,
            str(os.getpid()),
            compact(node_env()),
        ] + args
        LOG.info("Starting Nitro %s. Data at ~/.sickb-herd/data", VERSION)
        proc = sp.Popen(
            command,
            stdin=sp.DEVNULL,
            stdout=sp.PIPE,
            stderr=sp.STDOUT,
            start_new_session=True,
            cwd=ROOT,
        )
        saved = {}
        reader = threading.Thread(target=pipe_log, args=(proc.stdout, nlog, saved), daemon=True)
        reader.start()
        next_disk = 0
        begun = time.monotonic()
        next_heartbeat = begun + 300
        try:
            while not stopping() and proc.poll() is None:
                now = time.monotonic()
                if now >= next_disk:
                    require(
                        shutil.disk_usage(ROOT).free >= RESERVE,
                        "Low disk space. Free at least 2 GiB, then use python3 -I -B sickb.py run.",
                    )
                    next_disk = now + 15
                if net.blocked:
                    raise LocalError(net.blocked)
                progress.tick()
                observe(progress)
                if now > next_heartbeat:
                    LOG.info(
                        "Progress %s | local %s | safe %s | payloads %s",
                        progress.data.get("phase"),
                        progress.data.get("height"),
                        progress.data.get("safe"),
                        net.das_ok,
                    )
                    next_heartbeat = now + 300
                if now - progress.last_readable > 1200 and now - net.last_parent > 600:
                    LOG.warning("No local or parent response. Restarting the reader.")
                    break
                STOP.wait(1)
        finally:
            try:
                if proc.poll() is None:
                    progress.save("Saving local state", True)
            finally:
                stop_child(proc)
                reader.join(timeout=5)
                if proc.returncode == 0 and "saved" in saved:
                    progress.data["height"] = saved["saved"]
                    LOG.info("State written through block %d", saved["saved"])
                LOG.info("Nitro exited with code %s", proc.returncode)
        require(
            proc.returncode == 0 or not stopping(),
            "Nitro failed during shutdown. Check the local logs.",
        )
        return time.monotonic() - begun


def number(val):
    if not re.fullmatch(r"(?:0|[1-9][0-9]{0,15})", val) or int(val) > MAX_NUMBER:
        raise argparse.ArgumentTypeError("Use a non-negative, decimal block number.")
    return int(val)


def block_receipt(n):
    require(type(n) is int and 0 <= n <= MAX_NUMBER, "Unexpected height.")
    h = int(local("eth_blockNumber"), 16)
    require(n <= h, "This block is still ahead of the node.")
    anchored(h, set())
    pair = chain_pair(n)
    require(all(type(v) is str and HEX32.fullmatch(v) for v in pair), "Invalid block data.")
    require(pair == chain_pair(n), "The block changed while reading it.")
    return dict(
        kind="local-history", chainId=5016, block=dict(height=n, hash=pair[0], root=pair[1])
    )


def matching_sample(progress, target):
    net = progress.net
    net.request(REFERENCE, "eth_chainId", [])
    safe = net.request(REFERENCE, "eth_getBlockByNumber", ["safe", False])
    check(
        type(safe) is dict
        and HEX32.fullmatch(safe.get("hash", ""))
        and HEX32.fullmatch(safe.get("stateRoot", "")),
        "Missing reference.",
    )
    goal = int(safe["number"], 16)
    check(306978 <= goal <= MAX_NUMBER, "Invalid reported safe block.")
    n = goal if target is None else target
    if n > goal or int(local("eth_blockNumber"), 16) < n:
        return None
    b = safe if n == goal else net.request(REFERENCE, "eth_getBlockByNumber", [hex(n), False])
    check(b and int(b["number"], 16) == n, "Reference height unavailable.")
    result = block_receipt(n)
    item = result["block"]
    require(
        (item["hash"], item["root"]) == (b["hash"], b["stateRoot"]),
        "Block hash or state root disagrees with reference. Check both sources.",
    )
    if target is None and local("eth_syncing") is not False:
        return None
    return result


class Session:
    def __init__(self, args):
        self.continuous = args.action == "run"
        self.target = getattr(args, "to", None)
        self.deadline = None if self.continuous else time.monotonic() + args.minutes * 60
        self.next_note = 0
        self.next_try = 0
        self.answer = None

    def time_limit(self):
        if self.deadline is not None and time.monotonic() >= self.deadline:
            raise LocalError(
                "Sync budget reached before a match. Rerun to resume the saved database."
            )

    def observe(self, progress):
        self.time_limit()
        d = progress.data
        now = time.monotonic()
        if now >= self.next_note:
            self.next_note = now + 60
            print(
                "SickB 5016 |",
                d["phase"],
                "| local",
                d.get("height"),
                "| reported safe",
                d.get("safe"),
                "|",
                d.get("notice", ""),
                file=sys.stderr,
                flush=True,
            )
        if d.get("comparison"):
            raise LocalError("Reported safe block disagrees with local data. Check both sources.")
        if self.continuous or not d.get("live") or now < self.next_try:
            return
        if self.target is None:
            if not d.get("verified") or d.get("nitro_sync") is not False:
                return
        elif d.get("height", -1) < self.target or d.get("safe", -1) < self.target:
            return
        self.next_try = now + 45
        try:
            self.answer = matching_sample(progress, self.target)
        except (OSError, RemoteError, ValueError, KeyError, TypeError):
            print(
                "Reading unavailable. Will retry within the sync budget.",
                file=sys.stderr,
                flush=True,
            )
            return
        if progress.net.blocked:
            raise LocalError(progress.net.blocked)
        if self.answer:
            STOP.set()


def supervise(args):
    session = Session(args)
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda *_: STOP.set())
    file_log(LOG, "node.log", 384 * 1024)
    nlog = logging.getLogger("sickb-nitro")
    file_log(nlog, "nitro.log", 1024 * 1024)
    progress = None
    try:
        PAUSED.unlink(missing_ok=True)
        prepare()
        failures = 0
        while not stopping():
            session.time_limit()
            require(
                shutil.disk_usage(ROOT).free >= RESERVE, "Less than 2 GiB free. The node stopped."
            )
            net = Network()
            progress = Progress(net)
            progress.save("Opening the local database", True)
            try:
                net.parent("eth_chainId", [])
            except RemoteError as exc:
                net.problem(str(exc))
                print(
                    "Waiting for the parent RPC. Check the connection.", file=sys.stderr, flush=True
                )
                uptime = 0
            else:
                if stopping():
                    break
                uptime = cycle(net, progress, nlog, session.observe)
                if net.blocked:
                    raise LocalError(net.blocked)
            if stopping():
                break
            failures = 0 if uptime >= 600 else min(6, failures + 1)
            require(
                failures < 6, "Repeated startup failures. Check the local logs before resuming."
            )
            delay = min(180, 5 * 2**failures)
            progress.data.update(live=False, verified=False)
            progress.save("Retrying in " + str(delay) + "s", True)
            if session.deadline:
                delay = min(delay, max(0, session.deadline - time.monotonic()))
            wait_ready(delay)
    finally:
        if progress:
            progress.data.update(live=False, verified=False)
            progress.save("Offline", True)
    if not session.continuous:
        require(session.answer is not None, "Stopped before a match. No receipt.")
        scope = (
            "reported safe block with Nitro caught up"
            if session.target is None
            else "requested historical block only"
        )
        print(
            "MATCH at",
            session.answer["block"]["height"],
            "|",
            scope,
            "| process stopped",
            file=sys.stderr,
            flush=True,
        )
        print(compact(session.answer))
    else:
        print("Stopped. Rerun with run to resume from disk.", file=sys.stderr)


def minutes(x):
    if not x.isdecimal() or len(x) > 4 or not 1 <= int(x) <= 1440:
        raise argparse.ArgumentTypeError("Use a minute limit between 1 and 1440.")
    return int(x)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    actions = ap.add_subparsers(dest="action")
    actions.add_parser("preflight", help="local checks only, no writes or downloads")
    sync = actions.add_parser(
        "sync", help="run until a match, save, exit and print one local JSON receipt"
    )
    sync.add_argument(
        "--to",
        type=number,
        metavar="BLOCK",
        help="compare one historical block instead of catching up fully",
    )
    sync.add_argument(
        "--minutes",
        type=minutes,
        default=360,
        help="sync time budget before graceful shutdown, default 360",
    )
    actions.add_parser(
        "run", help="stay in the foreground and follow published history until stopped"
    )
    actions.add_parser("status", help="show the status of the local node")
    actions.add_parser("verify", help="compare the running node with the public reference")
    actions.add_parser("stop", help="request a graceful shutdown and wait for disk writes")
    reading = actions.add_parser(
        "receipt", help="print one local historical fingerprint, no public queries"
    )
    reading.add_argument("height", type=number)
    args = ap.parse_args()
    host()
    if args.action in (None, "preflight"):
        return preflight()
    os.umask(0o077)
    if args.action in ("sync", "run"):
        initialize()
        lock = lockfile(RUN)
        require(lock is not None, "Another local node is active. Use status or receipt.")
        with lock:
            return supervise(args)
    require(ROOT.exists(), "No Linux node found. Use sync or run.")
    validate_root()
    if args.action == "status":
        return status()
    require(RUN.exists() and running(), "The local node is offline.")
    if args.action == "verify":
        return verify_now()
    if args.action == "receipt":
        return print(compact(block_receipt(args.height)))
    if args.action == "stop":
        if not PAUSED.exists():
            write_file(PAUSED, "Manual pause.\n")
        end = time.monotonic() + 180
        while running() and time.monotonic() < end:
            time.sleep(0.5)
        require(
            not running(), "Still saving state. Wait for status to report that the node is offline."
        )
        print("Stopped. Saved data retained.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
    except (LocalError, RemoteError) as exc:
        sys.exit("SickB stopped. " + str(exc))
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        tarfile.TarError,
        sp.SubprocessError,
        http.client.HTTPException,
    ) as exc:
        sys.exit(
            "SickB stopped. "
            + type(exc).__name__
            + ". Check permissions, connection, disk and local logs."
        )
