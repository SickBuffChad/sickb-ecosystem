#!/usr/bin/env python3
"""Offline checks for the public runner and receipt format. No downloads or live sockets."""

import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
TABLET = "167d0f009915b6c79c6a13d0019543d10e08969ae39f05ede706905e060a8700"
SAMPLE = dict(
    chainId=5016,
    kind="local-history",
    block=dict(
        height=759,
        hash="0x1460f7719e64232d5623bd4ab57ad7050fa49e7c6bbca2e4a790e138d22d9282",
        root="0x51410601153cd147f15fe044d03135cf0c1350a5c014cb96324eba0ac2a3115c",
    ),
)


def script(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


receipt = script("receipt")


class Checks(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.enter(patch.dict(os.environ, HOME=home.name))
        self.enter(
            patch("socket.socket.connect", side_effect=AssertionError("Unexpected live socket"))
        )
        self.node = script("sickb")

    def enter(self, ctx):
        val = ctx.__enter__()
        self.addCleanup(ctx.__exit__, None, None, None)
        return val

    def test_tablet_unchanged(self):
        path = HERE / "sickb-install.sh"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), TABLET)
        subprocess.run(["bash", "-n", str(path)], check=True)
        inner = (
            path.read_text()
            .split("<<'SICKB_INSTALL_PYTHON'\n", 1)[1]
            .split("\nSICKB_INSTALL_PYTHON\n", 1)[0]
            + "\n"
        )
        self.assertIn(hashlib.sha256(inner.encode()).hexdigest(), path.read_text())
        self.assertIn(self.node.CONFIG, inner)
        self.assertIn(self.node.WASM, inner)
        compile(inner, "embedded tablet runner", "exec")

    def test_identity(self):
        s = self.node
        self.assertEqual(s.sha(s.CHAIN.encode()), s.CONFIG)
        c = json.loads(s.CHAIN)[0]
        self.assertEqual((c["chain-id"], c["parent-chain-id"]), (5016, 42161))
        self.assertEqual(c["rollup"]["sequencer-inbox"].lower(), s.INBOX)
        self.assertTrue(c["chain-config"]["arbitrum"]["DataAvailabilityCommittee"])
        self.assertEqual(s.ANCHORS[0], (receipt.GENESIS_HASH, receipt.GENESIS_ROOT))
        self.assertEqual(s.TAG, s.VERSION)

    def test_arguments(self):
        s = self.node
        flags = s.nitro_cmd("http://127.0.0.1:1/mock")
        for f in [
            "--node.sequencer=false",
            "--node.staker.enable=false",
            "--node.batch-poster.enable=false",
            "--node.block-validator.enable=false",
            "--node.delayed-sequencer.enable=false",
            "--execution.sequencer.enable=false",
            "--execution.forwarding-target=null",
            "--http.addr=",
            "--ws.addr=",
            "--auth.addr=",
            "--metrics=false",
            "--ipc.path=" + str(s.SOCK),
        ]:
            self.assertEqual(flags.count(f), 1)
        self.assertEqual(set(s.node_env()), {"TMPDIR", "HOME", "GOMAXPROCS", "GOMEMLIMIT"})

    def test_restricted_methods(self):
        s = self.node
        network = s.Network()
        for m in ["eth_sendTransaction", "eth_sendRawTransaction", "personal_sign", "eth_sign"]:
            self.assertRaises(s.RemoteError, network.parent, m, [])
            self.assertRaises(s.LocalError, s.local, m)
        self.assertRaises(s.RemoteError, network.parent, "eth_call", [{"to": "0x" + "0" * 40}])
        self.assertRaises(s.RemoteError, network.das, "unrecognized")
        self.assertRaises(s.RemoteError, s.RefuseRedirect().redirect_request)

    def test_corrupt_or_oversized_download(self):
        s = self.node
        digest = s.sha(b"abc")
        s.copy_checked(io.BytesIO(b"abc"), None, 3, digest)
        for body in (b"ab", b"abcd", b"adc"):
            self.assertRaises(s.LocalError, s.copy_checked, io.BytesIO(body), None, 3, digest)

    def test_bad_runtime(self):
        s = self.node
        s.initialize()
        s.BIN.mkdir(mode=0o700)
        (s.BIN / "nitro").write_bytes(b"invalid")
        (s.BIN / "nitro").chmod(0o700)
        self.assertRaises(s.LocalError, s.verify_files)

    def test_existing_and_linked_folders(self):
        s = self.node
        x = self.home / "owned"
        x.mkdir()
        (x / "keep").write_bytes(b"kept")
        s.ROOT.symlink_to(x)
        self.assertRaises(s.LocalError, s.initialize)
        self.assertEqual((x / "keep").read_bytes(), b"kept")
        s.ROOT.unlink()
        s.ROOT.mkdir(mode=0o700)
        (s.ROOT / "keep").write_bytes(b"kept")
        with self.assertRaises((OSError, s.LocalError)):
            s.initialize()
        self.assertEqual([p.name for p in s.ROOT.iterdir()], ["keep"])

    def test_private_and_single_instance(self):
        s = self.node
        s.initialize()
        self.assertEqual(s.ROOT.stat().st_mode & 0o777, 0o700)
        with s.lockfile(s.RUN):
            self.assertTrue(s.running())
            self.assertIsNone(s.lockfile(s.RUN))
        self.assertFalse(s.running())

    def test_wrong_chain(self):
        s = self.node
        with patch.object(s, "local", return_value="0x1"):
            self.assertRaises(s.LocalError, s.anchored, 0, set())

    def test_mismatch_pin(self):
        s = self.node
        with (
            patch.object(s, "local", return_value=hex(5016)),
            patch.object(s, "chain_pair", return_value=("bad", "bad")),
        ):
            self.assertRaises(s.LocalError, s.anchored, 88, set())

    def test_budget_and_numbers(self):
        s = self.node
        for raw in ("-1", "0x10", "+1", "1e4", "01", "9007199254740992", "-"):
            self.assertRaises(argparse.ArgumentTypeError, s.number, raw)
        for raw in ("-1", "0", "1441", "long", "2.2"):
            self.assertRaises(argparse.ArgumentTypeError, s.minutes, raw)
        c = s.Session(SimpleNamespace(action="sync", to=759, minutes=1))
        c.deadline = 0
        self.assertRaises(s.LocalError, c.time_limit)

    def test_stop_modes(self):
        s = self.node
        for kind in ("run", "sync"):
            args = SimpleNamespace(action=kind, to=759, minutes=1)
            s.initialize()
            s.STOP.set()
            with (
                patch.object(s, "prepare"),
                patch.object(s, "file_log"),
                patch.object(s.signal, "signal"),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                if kind == "run":
                    s.supervise(args)
                else:
                    self.assertRaises(s.LocalError, s.supervise, args)
            s.STOP.clear()

    def test_safe_check_and_disagreement(self):
        s = self.node
        h = 306978
        block = {"number": hex(h), "hash": s.ANCHORS[h][0], "stateRoot": s.ANCHORS[h][1]}
        p = SimpleNamespace(
            net=SimpleNamespace(
                request=lambda src, m, params: hex(5016) if m == "eth_chainId" else block
            )
        )

        def call(m, *args):
            return {"eth_chainId": hex(5016), "eth_blockNumber": hex(h), "eth_syncing": False}[m]

        with patch.object(s, "local", call), patch.object(s, "chain_pair", lambda n: s.ANCHORS[n]):
            self.assertEqual(s.matching_sample(p, None)["block"]["height"], h)
            self.assertIsNone(s.matching_sample(p, h + 1))
            block["hash"] = "0x" + "0" * 64
            self.assertRaises(s.LocalError, s.matching_sample, p, None)

    def test_receipt_rejections(self):
        badpath = self.home / "invalid.json"
        for raw in [
            json.dumps(dict(SAMPLE, chainId=1)),
            json.dumps(dict(SAMPLE, extra="ignored")),
            json.dumps(SAMPLE).replace("759", "true"),
            json.dumps(SAMPLE).replace("759", "-1"),
            '{"chainId":1,' + json.dumps(SAMPLE)[1:],
            json.dumps(SAMPLE)[:75],
            "!" * 2049,
        ]:
            badpath.write_text(raw)
            self.assertRaises(ValueError, receipt.load, badpath)
        good = receipt.validate(SAMPLE)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(receipt.compare(good, good), 0)
            self.assertEqual(receipt.compare(good, dict(good, height=758)), 3)
            self.assertEqual(receipt.compare(good, dict(good, root="0x" + "a" * 64)), 2)


if __name__ == "__main__":
    unittest.main()
