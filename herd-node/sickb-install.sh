#!/data/data/com.termux/files/usr/bin/bash
# SickB 5016 | Persistent full node for 64-bit ARM Termux
# Run the saved file with bash. Do not paste this long file into a busy terminal.
# Downloads pinned public Nitro software and syncs historical and future batches.
# Installs automatic startup hooks for Termux:Boot and interactive Bash logins.
# Uses the Termux wake lock by default. "sickb stop" saves and pauses the node.
# No wallets, seed phrases, funded accounts, public RPC, or signing roles.
(
set -euo pipefail
umask 077
fail() { printf 'SickB: %s\n' "$*" >&2; exit 1; }
[ "$(id -u)" != 0 ] || fail "Run inside regular Termux without root."
[ -n "${PREFIX:-}" ] && [ -x "$PREFIX/bin/pkg" ] && [ -d "$HOME" ] || fail "Run this installer inside Termux."
[ "$(uname -m)" = aarch64 ] && [ "$(dpkg --print-architecture)" = aarch64 ] || fail "This build requires 64-bit ARM Termux."
missing=()
for pair in python:python curl:curl qemu-aarch64:qemu-user-aarch64; do
    command -v "${pair%%:*}" >/dev/null 2>&1 || missing+=("${pair#*:}")
done
if [ "${#missing[@]}" -gt 0 ]; then
    printf 'Installing missing Termux packages: %s\n' "${missing[*]}"
    pkg install -y "${missing[@]}" || fail "Package installation failed. Check the Termux package mirror and rerun."
fi
[ -x "$PREFIX/bin/python" ] && [ -x "$PREFIX/bin/sh" ] || fail "Python or sh missing from Termux."
command -v qemu-aarch64 >/dev/null || fail "The qemu-user-aarch64 package is unavailable."
"$PREFIX/bin/python" -I -B -c 'import sys;sys.exit(sys.version_info<(3,10))' || fail 'Python 3.10 or newer required.'
printf 'SickB full node | ARM64 Termux | 5016 on 42161\n'
setup_file=$(mktemp "$HOME/.sickb-install.XXXXXXXX")
trap 'rm -f -- "$setup_file"' EXIT
cat > "$setup_file" <<'SICKB_INSTALL_PYTHON'
"""SickB read-only Nitro node for ARM64 Termux. Python standard library only."""
import base64
import collections
import contextlib
import fcntl
import hashlib
import http.server
import http.client
import json
import logging
import logging.handlers
import os
import re
import secrets
import shutil
import signal
import socket
import subprocess as sp
import sys
import tarfile
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

RELEASE = '1.0.1'
HOME = Path.home()
ROOT = HOME / '.sickb'
DATA = ROOT / 'data'
SOCK = ROOT / 'node.ipc'
RUN = ROOT / 'run.lock'
STATE = ROOT / 'state.json'
PARENT = 'https://arb1.arbitrum.io/rpc'
MIRROR = 'https://das.sickb.io/get-by-hash/'
REFERENCE = 'https://rpc-mainnet.sickb.io'
DEPLOY = 469493710
GENESIS_PARENT = '0xb2758975685db8a5ca19c05ad2458d26a04bfe0f600666f6d27f60d4f73541d6'
INBOX = '0x7d3a5b12568dd638e339fadf38374bb67916ee41'
ROLLUP = '0x956214230e639d469c4cd161aa22e785a6673c27'
BRIDGE = '0xf3e8589b78755acd2f2c737cb77f9e6f60f0072e'
ANCHORS = {
    0: ('0x0e03d8da813ee7c3b0d0c682691176b77c4c5a7a9510dbdb97af7edffe729785',
        '0x1688dbe49e91bfa8bf1cf8719cc67fa74947e5fadd7dfa520ce0b299a8cd2ef3'),
    88: ('0x1633b4ef3dc608b1b7d9e620fd51db348a7db17b483554606efd7b425cd2b93d', '0xf2e97179465803fe21769668bd5dc1a775ca04c26c77f88f2eecfb99ede26bbe'),
    306978: ('0xc14759cc06f2cc0c0d98073f4b0f9dd651e570fd1b38ab12060afd1d04ab24da',
             '0xf5d9b0fefb310f35bb2bfe3aa2288f3c1b517363757f468f6909c74e11d35b07'),
}
VERSION = 'v3.10.1-d7f07be'
# offchainlabs/nitro-node, index sha256:0c0073bd312a2d14fbc6482056c07e9b66d4600ee2f01ab9f5e12e2190bb4317
# Linux/arm64 manifest sha256:762d2d04de7617b4ff066e6df304852db4c187f90e553cffd125bae56d7a60fc
BASE = '50c357392d03b4f5f6a3a99eedf32bd40a7800f1345b377cd9192e0e543a84c2'
NITRO = 'c1ef8d8efb4da0d669ef3d3bdbfb2c68efb42db96160f29b158ed96438ed3894'
CONFIG = 'd9e3bd43000db9e5aa4ac125d26d6ddff7f20fc7bcd0f4ced8adceb33ce10a6b'

CHAIN='[\n  {\n    "chain-id": 5016,\n    "parent-chain-id": 42161,\n    "parent-chain-is-arbitrum": true,\n    "chain-name": "SickB Chain",\n    "chain-config": {\n      "chainId": 5016,\n      "homesteadBlock": 0,\n      "daoForkBlock": null,\n      "daoForkSupport": true,\n      "eip150Block": 0,\n      "eip150Hash": "0x0000000000000000000000000000000000000000000000000000000000000000",\n      "eip155Block": 0,\n      "eip158Block": 0,\n      "byzantiumBlock": 0,\n      "constantinopleBlock": 0,\n      "petersburgBlock": 0,\n      "istanbulBlock": 0,\n      "muirGlacierBlock": 0,\n      "berlinBlock": 0,\n      "londonBlock": 0,\n      "clique": { "period": 0, "epoch": 0 },\n      "arbitrum": {\n        "EnableArbOS": true,\n        "AllowDebugPrecompiles": false,\n        "DataAvailabilityCommittee": true,\n        "InitialArbOSVersion": 32,\n        "InitialChainOwner": "0xc537F5856084ffbB1447059F84eFd7D6102e1918",\n        "GenesisBlockNum": 0,\n        "MaxCodeSize": 24576,\n        "MaxInitCodeSize": 49152\n      }\n    },\n    "rollup": {\n      "bridge": "0xF3e8589b78755ACD2F2C737CB77f9E6f60f0072e",\n      "inbox": "0xd7A495A370d91D8e2BE34618DF0B684864d8e992",\n      "sequencer-inbox": "0x7d3a5b12568dd638e339FADf38374BB67916eE41",\n      "rollup": "0x956214230e639d469c4cd161AA22e785a6673c27",\n      "validator-wallet-creator": "0xB7FE37712e46F28C8f22Ec4bAA33A09fb8B52BD0",\n      "deployed-at": 469493710\n    }\n  }\n]\n'
WASM='0xc2c02df561d4afaf9a1d6785f70098ec3874765c638e3cb6dbe8d3c83333e14c'

BIN = ROOT / 'runtime' / VERSION
LOG = logging.getLogger('sickb')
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
    return json.dumps(v, sort_keys=True, separators=(',',':'))

def sha(b):
    return hashlib.sha256(b).hexdigest()

def local(method, *args, timeout=6):
    require(method in ('eth_chainId','eth_blockNumber','eth_getBlockByNumber','eth_syncing'), 'Local read not allowed')
    x = {'jsonrpc':'2.0','method':method,'params':args,'id':1}
    with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        s.connect(str(SOCK))
        s.sendall(compact(x).encode()+b'\n')
        with s.makefile('rb') as f:
            r=json.loads(f.readline(8388608))
    check('result' in r and r.get('id')==1,'Local RPC starting or busy')
    return r['result']

def nitro_cmd(base):
    exe=shutil.which('qemu-aarch64')
    require(exe, 'Missing qemu-aarch64. Re-run the installer.')
    return [
        exe, '-L', str(BIN), str(BIN/'nitro'),
        '--chain.name=SickB Chain','--chain.info-files='+str(ROOT/'chain.json'),
        '--validation.wasm.allowed-wasm-module-roots='+WASM,
        '--parent-chain.connection.url='+base,'--parent-chain.id=42161',
        '--persistent.chain='+str(DATA),'--persistent.global-config='+str(ROOT/'cfg'),
        '--persistent.handles=128','--node.sequencer=false','--node.batch-poster.enable=false',
        '--node.staker.enable=false','--node.delayed-sequencer.enable=false',
        '--node.feed.output.enable=false','--node.block-validator.enable=false',
        '--node.da.anytrust.enable=true','--node.da.anytrust.rest-aggregator.enable=true',
        '--node.da.anytrust.rest-aggregator.urls='+base,
        '--execution.sequencer.enable=false','--execution.forwarding-target=null',
        # Shorter than Nitro’s one-hour processing-time default for interrupted mobile use.
        '--execution.caching.trie-time-limit=2m',
        '--execution.caching.database-cache=192','--execution.caching.snapshot-cache=64',
        '--execution.caching.trie-clean-cache=64','--execution.caching.trie-dirty-cache=96',
        '--node.inbox-reader.default-blocks-to-read=250000','--node.inbox-reader.max-blocks-to-read=250000',
        '--node.parent-chain-reader.poll-only=true','--node.parent-chain-reader.poll-interval=30s',
        '--node.parent-chain-reader.poll-timeout=35s',
        '--http.addr=','--auth.addr=','--ipc.path='+str(SOCK),'--ws.addr=','--metrics=false']

def node_env():
    return dict(HOME=str(ROOT), TMPDIR=str(ROOT/'tmp'), GOMAXPROCS='2', GOMEMLIMIT='1500MiB')

# Only requests from the private Nitro process are served. No user-facing RPC.
class RefuseRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        raise RemoteError('Refused a redirected data request')

PUBLIC_READS=frozenset(('eth_getBlockByNumber','eth_getBlockByHash','eth_getTransactionByBlockHashAndIndex',
    'eth_getTransactionByHash','eth_getTransactionReceipt','eth_getTransactionByBlockNumberAndIndex',
    'eth_chainId','eth_blockNumber','eth_getLogs','eth_getCode','eth_config','eth_call','eth_getStorageAt'))
HEX32=re.compile(r'0x[a-f0-9]{64}',re.I)
ADDRESS=re.compile(r'0x[a-f0-9]{40}',re.I)

class Network:
    """Fixed HTTPS upstreams. Pace reads and back off per endpoint on errors."""
    def __init__(self):
        self.open=urllib.request.build_opener(RefuseRedirect()).open
        self.locks={u:threading.Lock() for u in (PARENT,REFERENCE,MIRROR)}
        self.times=collections.defaultdict(float)
        self.retry=collections.defaultdict(float)
        self.stats=collections.Counter()
        self.ratelog={}
        self.last_problem=''
        self.problem_time=0
        self.das_ok=0
        self.last_parent=0
        self.bytes=0
        self.memo=collections.OrderedDict()
        self.weight=0
        self.guard=threading.RLock()

    def problem(self,text):
        now=time.time()
        with self.guard:
            self.last_problem=text[:140]
            self.problem_time=now
            if now-self.ratelog.get(text,0)>90:
                LOG.warning('Network: %s',self.last_problem)
                if len(self.ratelog)>128:self.ratelog.clear()
                self.ratelog[text]=now

    def request(self,source,method,p):
        if source==MIRROR:
            check(method=='das' and re.fullmatch('[a-f0-9]{64}',p),'Invalid DAS hash')
            url=source+p
            body=None
        else:
            check((source==PARENT and method in PUBLIC_READS) or
                  (source==REFERENCE and method in ('eth_chainId','eth_getBlockByNumber')), 'RPC denied')
            url=source
            body=compact(dict(id=1,jsonrpc='2.0',method=method,params=p)).encode()
        hdr={'User-Agent':'SickB-Termux/'+RELEASE,'Accept-Encoding':'identity','Content-Type':'application/json'}
        req=urllib.request.Request(url,body,headers=hdr)
        label={PARENT:'Arbitrum One',MIRROR:'AnyTrust mirror',REFERENCE:'SickB reference'}[source]
        with self.locks[source]:
            if self.retry[source]>time.monotonic():
                raise RemoteError(label+' cooling down')
            if STOP.wait(max(0,self.times[source]+0.26-time.monotonic())):
                raise RemoteError('Stopping')
            self.times[source]=time.monotonic()
            self.stats[method]+=1
            limit=4*1024**2 if source==MIRROR else 12*1024**2
            try:
                with self.open(req,timeout=16) as r:
                    check(r.status==200 and r.geturl()==url,label+' unexpected response')
                    data=r.read(limit+1)
                self.bytes+=len(data)
                check(len(data)<=limit,label+' response too large')
                ans=json.loads(data)
            except urllib.error.HTTPError as exc:
                if exc.code in (429,503):
                    delay=exc.headers.get('Retry-After','')
                    delay=max(30,min(900,int(delay))) if delay.isdigit() and len(delay)<8 else 60
                    self.retry[source]=time.monotonic()+delay
                raise RemoteError(label+' HTTP '+str(exc.code)) from None
            except (ValueError,OSError,EOFError,http.client.HTTPException):
                self.retry[source]=time.monotonic()+4
                raise RemoteError(label+' unavailable over HTTPS') from None
        check(isinstance(ans,dict),label+' invalid reply')
        if source==MIRROR:
            check(isinstance(ans.get('data'),str),'Mirror returned no data')
            try:
                raw=base64.b64decode(ans['data'],validate=True)
            except (ValueError,TypeError):
                raise RemoteError('Mirror rejected bad encoding') from None
            check(0<len(raw)<=3*1024**2,'Mirror size error')
            self.das_ok+=1
            return {'data':ans['data']}
        check(ans.get('id')==1 and ans.get('jsonrpc')=='2.0',label+' invalid RPC envelope')
        if 'error' in ans:
            err=ans['error'] if isinstance(ans['error'],dict) else {}
            code=err.get('code')
            detail=str(err.get('message','')).lower()
            if code in (-32005,429) or 'rate limit' in detail or 'too many requests' in detail:
                self.retry[source]=time.monotonic()+60
                raise RemoteError(label+' throttled')
            if method=='eth_getLogs' and ('range' in detail or 'query spans' in detail or
                                           'too many results' in detail or 'more than' in detail):
                raise RangeLimit('Provider log range limit')
            raise RemoteError(label+' '+method+' error '+str(code)[:10])
        check('result' in ans,label+' missing result')
        v=ans['result']
        if method=='eth_chainId':
            check(isinstance(v,str) and re.fullmatch(r'0[xX][0-9a-fA-F]{1,64}',v) and
                  int(v,16)==(42161 if source==PARENT else 5016),label+' chain ID mismatch')
        # The reader watchdog measures elapsed time on the monotonic clock.
        if source==PARENT:self.last_parent=time.monotonic()
        return v

    def remember(self,k,ttl,fetch):
        with self.guard:
            now=time.monotonic()
            if k in self.memo:
                until,val,size=self.memo.pop(k)
                if until>now:
                    self.memo[k]=(until,val,size)
                    return val
                self.weight-=size
        v=fetch()
        if v is None:return None
        size=len(compact(v))+len(k)
        if size<2*1024**2:
            with self.guard:
                if k in self.memo:self.weight-=self.memo.pop(k)[2]
                while self.memo and (len(self.memo)>=384 or self.weight+size>12*1024**2):
                    self.weight-=self.memo.popitem(last=False)[1][2]
                self.memo[k]=(time.monotonic()+ttl,v,size)
                self.weight+=size
        return v

    def parent(self,m,p):
        check(m in PUBLIC_READS and isinstance(p,list),'Restricted method')
        if m=='eth_call':
            check(isinstance(p[0],dict) and str(p[0].get('to','')).lower() in (INBOX,ROLLUP,BRIDGE),
                  'Contract read denied')
        if m=='eth_getLogs':
            return self.logs(p[0])
        if m=='eth_getBlockByNumber':
            check(p[1] is False,'Only block header queries supported')
        def go():return self.request(PARENT,m,p)
        if m in ('eth_getTransactionByBlockHashAndIndex','eth_getBlockByHash'):
            return self.remember(compact([m,p]),300,go)
        if m in ('eth_getBlockByNumber','eth_getCode','eth_config','eth_chainId'):
            return self.remember(compact([m,p]),15,go)
        return go()

    def logs(self,q):
        addr=q.get('address')
        addr=[addr] if isinstance(addr,str) else addr
        check(isinstance(addr,list) and 0<len(addr)<=64 and all(ADDRESS.fullmatch(x) for x in addr),
              'Invalid contract filter')
        aa={x.lower() for x in addr}
        check(isinstance(q.get('topics'),list) and q['topics'],'Missing event filter')
        # Number-based requests also work for some old blocks for which the public
        # RPC cannot look up logs by hash. Enforce the requested hash on every log.
        if 'blockHash' in q:
            bh=q['blockHash'].lower()
            check(HEX32.fullmatch(bh),'Invalid log block hash')
            if bh==GENESIS_PARENT:
                n=DEPLOY
            else:
                h=self.parent('eth_getBlockByHash',[bh,False])
                check(h and h.get('hash')==bh,'No verified header for log filter')
                n=int(h['number'],16)
            b=dict(q,fromBlock=hex(n),toBlock=hex(n))
            del b['blockHash']
            items=self.logs(b)
            check(all(e['blockHash']==bh for e in items),'Reorg during log read')
            if bh==GENESIS_PARENT:check(items,'Genesis input unavailable')
            return items
        lo,hi=int(q['fromBlock'],16),int(q['toBlock'],16)
        check(0<=lo<=hi and hi-lo<=500000,'Unexpected inbox window')
        def split():
            mid=(lo+hi)//2
            return self.logs(dict(q,toBlock=hex(mid)))+self.logs(dict(q,fromBlock=hex(mid+1)))
        if hi-lo>=90000 and (len(addr)>1 or len(q['topics'])>1 or
                              (isinstance(q['topics'][0],list) and len(q['topics'][0])>1)):
            return split()
        try:rows=self.request(PARENT,'eth_getLogs',[q])
        except RangeLimit:
            if hi-lo<=100:raise
            return split()
        check(isinstance(rows,list),'Invalid parent log response')
        for e in rows:
            check(e['address'].lower() in aa and e.get('removed') is False and
                  lo<=int(e['blockNumber'],16)<=hi and HEX32.fullmatch(e['blockHash']),
                  'Invalid parent event')
        return rows

    def das(self,name):
        check(re.fullmatch('[a-f0-9]{64}',name),'Invalid DAS request')
        # Nitro checks payload commitments and certificate data, including during catch-up.
        return self.remember('da:'+name,60,lambda:self.request(MIRROR,'das',name))

class RangeLimit(RemoteError):
    pass

class RelayHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def setup(self):
        super().setup()
        self.connection.settimeout(5)
    def answer(self,obj,code=200):
        data=compact(obj).encode()
        try:
            self.send_response(code)
            self.send_header('Content-Type','application/json')
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:pass
    def one(self,req):
        r={'jsonrpc':'2.0','id':req.get('id')}
        try:
            r['result']=self.server.net.parent(req['method'],req.get('params') or [])
        except Exception as exc:
            note=str(exc) if isinstance(exc,RemoteError) else 'Parent read '+type(exc).__name__
            self.server.net.problem(note)
            r['error']={'code':-32000,'message':note}
        return r
    def do_POST(self):
        if self.path!=self.server.route:return self.send_error(404)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=262144:return self.send_error(400)
            q=json.loads(self.rfile.read(size))
            if isinstance(q,list) and len(q)>32:return self.send_error(400)
            self.answer([self.one(v) for v in q] if isinstance(q,list) else self.one(q))
        except (KeyError,ValueError,OSError,TypeError,AttributeError):self.send_error(400)
    def do_GET(self):
        if not self.path.startswith(self.server.route+'/'):return self.send_error(404)
        suffix=self.path[len(self.server.route):]
        if suffix=='/health':return self.answer({})
        if not re.fullmatch('/get-by-hash/[a-f0-9]{64}',suffix):return self.send_error(404)
        try:self.answer(self.server.net.das(suffix.split('/')[-1]))
        except Exception as exc:
            self.server.net.problem(str(exc) if isinstance(exc,RemoteError) else 'DAS unavailable')
            self.answer({'error':'DAS unavailable'},503)

@contextlib.contextmanager
def relay(network):
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),RelayHandler) as srv:
        srv.net=network
        srv.route='/'+secrets.token_hex(24)
        worker=threading.Thread(target=srv.serve_forever,daemon=True)
        worker.start()
        try:yield 'http://127.0.0.1:'+str(srv.server_port)+srv.route
        finally:
            srv.shutdown()
            worker.join(5)

# Installation lives in Termux private storage, including every byte of the database.
import shlex
MARKER='SickB Termux full node | 5016 | managed file v1'
OWNER=ROOT/'.owner'
PAUSED=ROOT/'paused'
NOWAKE=ROOT/'no-wake-lock'
MANAGER=ROOT/'node.py'
PREFIX=Path(os.environ.get('PREFIX',str(Path(sys.executable).parent.parent)))
EXE=PREFIX/'bin'/'sickb'
BOOT=HOME/'.termux'/'boot'/'60-sickb'
PROFILE=PREFIX/'etc'/'profile.d'/'60-sickb.sh'
FILES={
 'nitro':'fdfb99d925c0f1258da87248a896d5965476a244f078683621075b6aafbd2b9b',
 'lib/ld-linux-aarch64.so.1':'add9309ee6f1252a4d018de9db5ed39100f8128037f45e387e07e279824d05a4',
 'lib/aarch64-linux-gnu/libc.so.6':'44b77ca3a741a38d3d0d855b293f5b9d50bac8368b717087cd7e76b3abccd6f9',
 'lib/aarch64-linux-gnu/libm.so.6':'3c4cb3be0b974edf05f023f85ab15107fb5afc2687163593d0d4cf8e80c17b39',
 'lib/aarch64-linux-gnu/libgcc_s.so.1':'046856f95f4636f1fc7c3a12bf4f3cd5634c2fc5145c3fdf7395d4f349fa69c7',
}

def write_file(path,payload,mode=0o600,durable=True):
    if isinstance(payload,str):payload=payload.encode()
    require(not path.is_symlink(),'Will not replace a symbolic link: '+path.name)
    temp=path.parent/('.pending-'+secrets.token_hex(8))
    try:
        with temp.open('xb') as fp:
            fp.write(payload)
            fp.flush()
            os.fchmod(fp.fileno(),mode)
            if durable:os.fsync(fp.fileno())
        os.replace(temp,path)
        if durable:
            d=os.open(path.parent,os.O_RDONLY)
            try:os.fsync(d)
            finally:os.close(d)
    finally:
        temp.unlink(missing_ok=True)

def initialize(installing=False):
    require(not ROOT.is_symlink(),'Refusing a linked node directory.')
    if installing:ROOT.mkdir(exist_ok=True,mode=0o700)
    require(ROOT.is_dir() and ROOT.stat().st_uid==os.getuid(),'No private node directory. Run the installer.')
    if installing and not OWNER.exists():
        require(not any(ROOT.iterdir()),'Existing ~/.sickb is not managed by this installer. Nothing replaced.')
        write_file(OWNER,MARKER)
    require(not OWNER.is_symlink() and OWNER.read_text()==MARKER,'Unknown installation directory.')
    ROOT.chmod(0o700)
    require(len(os.fsencode(SOCK))<106,'Termux home path is too long for a private socket.')
    for d in (DATA,ROOT/'tmp',ROOT/'runtime',ROOT/'cfg',ROOT/'logs'):
        require(not d.is_symlink(),'Refusing a linked private directory.')
        d.mkdir(exist_ok=True,mode=0o700)
    require(not BIN.is_symlink(),'Refusing a linked runtime.')

def hash_file(path):
    value=hashlib.sha256()
    with path.open('rb') as inp:
        for b in iter(lambda:inp.read(1024**2),b''):value.update(b)
    return value.hexdigest()

def verify_files(base):
    for name,h in FILES.items():
        p=base/name
        require(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(base.resolve())
                and hash_file(p)==h,'Runtime integrity check failed for '+p.name+'. The database is untouched.')
    return True

def verify_install():
    verify_files(BIN)
    require(sha((ROOT/'chain.json').read_bytes())==CONFIG,'Chain settings changed. Run the installer again.')
    require(shutil.which('qemu-aarch64'),'qemu-aarch64 is missing. Run the installer again.')

def install_runtime():
    if BIN.exists():
        verify_files(BIN)
        print('Verified installed Nitro. No software download needed.')
    else:
        require(shutil.disk_usage(ROOT).free>RESERVE+512*1024**2,'Free at least 2.5 GiB for startup.')
        curl=['curl','-q','-fsSL','--proto','=https','--proto-redir','=https',
              '--connect-timeout','20','--retry','2','--max-time','600']
        token_url='https://auth.docker.io/token?service=registry.docker.io&scope=repository:offchainlabs/nitro-node:pull'
        with tempfile.TemporaryDirectory(prefix='stage-',dir=BIN.parent) as temp:
            base=Path(temp)
            for layer,sz,mapping in (
                    (BASE,29218841,{'usr/lib/aarch64-linux-gnu/'+Path(k).name:k for k in FILES if k!='nitro'}),
                    (NITRO,99543927,{'usr/local/bin/nitro':'nitro'})):
                print('Downloading %d MB from Docker Hub...'%round(sz/1e6),flush=True)
                info=sp.check_output(curl+['--max-filesize','262144',token_url])
                token=json.loads(info)['token']
                require(re.fullmatch('[a-zA-Z0-9._=-]+',token),'Docker Hub did not return a read token.')
                dest=base/'archive.gz'
                url='https://registry-1.docker.io/v2/offchainlabs/nitro-node/blobs/sha256:'+layer
                sp.run(curl+['--max-filesize',str(sz),'--header','@-',url,'-o',str(dest)],
                       input=('Authorization: Bearer '+token+'\n').encode(),check=True)
                require(dest.stat().st_size==sz and hash_file(dest)==layer,'Docker layer failed SHA-256 verification.')
                with tarfile.open(dest,'r|gz') as tar:
                    for m in tar:
                        if m.name not in mapping:continue
                        require(m.isfile(),'Expected a regular file in the image.')
                        output=base/mapping.pop(m.name)
                        output.parent.mkdir(exist_ok=True,parents=True)
                        with tar.extractfile(m) as src,output.open('xb') as dst:
                            shutil.copyfileobj(src,dst,length=1024**2)
                            dst.flush()
                            os.fsync(dst.fileno())
                        output.chmod(0o700)
                        if not mapping:break
                require(not mapping,'Runtime layer incomplete.')
                dest.unlink()
            verify_files(base)
            base.rename(BIN)
    emulator=shutil.which('qemu-aarch64')
    require(emulator,'QEMU is missing from Termux.')
    build=sp.check_output([emulator,'-L',str(BIN),str(BIN/'nitro'),'--version'],
                          cwd=ROOT,env=node_env(),timeout=75,stderr=sp.STDOUT)
    require(VERSION in build.decode(errors='replace'),'QEMU could not confirm the required Nitro version.')
    print('Verified Linux ARM64 Nitro '+VERSION)

def wrappers():
    # No modification to ~/.bashrc or the user's other startup scripts.
    quote=lambda x:shlex.quote(str(x))
    header='#!'+str(PREFIX/'bin/sh')+'\n# '+MARKER+'\n'
    common=('export HOME='+quote(HOME)+' PREFIX='+quote(PREFIX)+'\n'
            'export PATH="$PREFIX/bin:/system/bin:${PATH:-}"\n')
    exe=header+common+'exec '+quote(PREFIX/'bin/python')+' -I -B -u '+quote(MANAGER)+' "$@"\n'
    boot=header+common+'exec '+quote(EXE)+' boot\n'
    profile=('# '+MARKER+'\n'
             'case "$-" in\n'
             '  *i*) if [ -x '+quote(EXE)+' ] && [ -f '+quote(MANAGER)+' ] && [ ! -f '+quote(PAUSED)+' ]; then\n'
             '         '+quote(EXE)+' resume </dev/null >/dev/null 2>&1 &\n'
             '       fi ;;\n'
             'esac\n')
    return {EXE:(exe,0o700),BOOT:(boot,0o700),PROFILE:(profile,0o600)}

def check_targets(targets):
    for q in targets:
        require(not q.is_symlink(),'Existing link left intact: '+str(q))
        if q.exists():
            require(q.is_file() and MARKER.encode() in q.read_bytes()[:500],
                    'Existing unrelated file left intact: '+str(q))

def install():
    require(sha(CHAIN.encode())==CONFIG,'Installer chain ID file failed verification.')
    targets=wrappers()
    check_targets(targets)
    for t in targets:
        t.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    install_runtime()
    script=Path(__file__).read_bytes()
    compile(script,str(MANAGER),'exec')
    write_file(ROOT/'chain.json',CHAIN)
    write_file(MANAGER,script)
    for target,(text,mode) in targets.items():
        write_file(target,text,mode)
    print('Installed the SickB launcher and startup scripts. Data stays in ~/.sickb/data.')
    if PAUSED.exists():
        print('Manual pause retained. Use sickb start to resume.')
    elif running():
        print('A node is already running. Use sickb restart to load this version.')
    else:
        start(auto=False)
    print('Use sickb status, sickb watch or sickb stop.')
    print('The node requests the shared Termux wake lock. Use sickb wake off to opt out.')
    print('Automatic boot needs a compatible Termux:Boot opened once. Opening Bash also resumes an unpaused node.')

def state_read():
    try:return json.loads(STATE.read_bytes())
    except (OSError,ValueError):return {}

def state_write(d):
    write_file(STATE,compact(dict(d,updated=int(time.time()))),durable=False)

def chain_pair(h):
    b=local('eth_getBlockByNumber',hex(h),False)
    check(b and int(b['number'],16)==h,'Local block not ready')
    return b['hash'],b['stateRoot']

def anchored(h,done):
    require(int(local('eth_chainId'),16)==5016,'Local chain is not SickB 5016. Check configuration.')
    for n,pin in ANCHORS.items():
        if n<=h and n not in done:
            require(chain_pair(n)==pin, 'Local block or state root differs at checkpoint '+str(n)+'. Check logs before restarting.')
            done.add(n)
            LOG.info('Verified local SickB checkpoint %s',n)

class Progress:
    def __init__(self,net):
        prev=state_read()
        self.data={'started':int(time.time()), 'phase':'Starting Nitro', 'height':prev.get('height'),
                   'live':False, 'verified':False}
        self.done=set()
        self.net=net
        self.next_check=0
        self.next_save=0
        self.last_tick=0
        self.ref={}
        self.lock=threading.Lock()
        self.active=False
        self.last_height=None
        self.last_progress=time.monotonic()
        self.last_readable=self.last_progress
        self.was_behind=True
        self.first_tip=False

    def save(self,phase=None,force=False):
        if phase:self.data['phase']=phase
        now=time.monotonic()
        if not force and now<self.next_save:return
        self.next_save=now+12
        self.data.update(free=shutil.disk_usage(ROOT).free, das=self.net.das_ok, rx=self.net.bytes)
        if time.time()-self.net.problem_time<150:
            self.data['notice']=self.net.last_problem
        else:self.data.pop('notice',None)
        state_write(self.data)

    def remote(self):
        try:
            self.net.request(REFERENCE,'eth_chainId',[])
            b=self.net.request(REFERENCE,'eth_getBlockByNumber',['safe',False])
            check(b and HEX32.fullmatch(b['hash']) and HEX32.fullmatch(b['stateRoot']),'Reference block unavailable')
            val={'height':int(b['number'],16),'hash':b['hash'],'root':b['stateRoot'],'time':int(time.time())}
            check(val['height']>=306978,'Reference behind historical checkpoint')
        except Exception:
            val={'error':True}
        with self.lock:
            self.ref=val
            self.active=False

    def tick(self):
        now=time.monotonic()
        if now<self.last_tick+5:return
        self.last_tick=now
        with self.lock:
            ref=self.ref
            if now>=self.next_check and not self.active:
                self.active=True
                self.next_check=now+(240 if self.was_behind else 120)
                threading.Thread(target=self.remote,daemon=True).start()
        self.data['verified']=False
        self.data['live']=False
        self.data.pop('comparison',None)
        try:
            h=int(local('eth_blockNumber'),16)
            anchored(h,self.done)
            sync=local('eth_syncing')
            self.last_readable=time.monotonic()
            if h!=self.last_height:
                self.last_height=h
                self.last_progress=now
                self.data['advanced']=int(time.time())
            self.data.update(height=h, live=True, checkpoint=max(self.done), nitro_sync=sync is not False)
            if not ref or ref.get('error') or time.time()-ref.get('time',0)>600:
                self.data.pop('safe',None)
                self.data.pop('safe_read',None)
                phase='Running. Reference unavailable' if ref else 'Checking reference'
            else:
                goal=ref['height']
                self.data.update(safe=goal,safe_read=ref['time'])
                if h<goal:
                    self.was_behind=True
                    phase='Catching up'
                else:
                    if self.was_behind:self.next_check=now
                    self.was_behind=False
                    pair=chain_pair(goal)
                    if pair==(ref['hash'],ref['root']):
                        self.data['verified']=True
                        phase='Safe block matches. Nitro is syncing' if sync is not False else 'Following posted batches'
                        if not self.first_tip:
                            LOG.info('Local hash and state root match reported safe block %d',goal)
                            self.first_tip=True
                    else:
                        phase='Reference differs. Check both sources'
                        self.data['comparison']='Check the public safe block before relying on this node.'
                        self.next_check=min(self.next_check,now+60)
            if h<self.data.get('safe',0) and now-self.last_progress>600:
                phase='Catching up slowly. Check connection and logs'
        except LocalError:raise
        except Exception as exc:
            phase='Waiting for local IPC' if now-self.last_readable<180 else 'Waiting for Nitro. Check logs'
            if now-self.last_readable>180:LOG.warning('IPC still not ready (%s)',type(exc).__name__)
        self.save(phase,force=self.data.get('phase')!=phase)

def age(t):
    n=max(0,int(time.time()-t))
    if n<60:return str(n)+'s ago'
    if n<3600:return str(n//60)+'m ago'
    return str(n//3600)+'h ago'

def status():
    d=state_read()
    live=running()
    if PAUSED.exists():
        label='Stopping' if live else 'Paused'
    elif not live:label='Offline'
    elif time.time()-d.get('updated',0)>120:label='Waiting for a fresh status update'
    else:label=d.get('phase','Starting')
    print('SickB 5016  |  '+label)
    h=d.get('height')
    if live and not PAUSED.exists() and d.get('live') and time.time()-d.get('updated',0)<100:
        try:
            current=int(local('eth_blockNumber',timeout=2),16)
            if h!=current:
                h=current
                if current<d.get('safe',0):d['verified']=False
        except (OSError,ValueError,RemoteError):d['live']=False
    if h is not None:
        fresh=live and d.get('live') and time.time()-d.get('updated',0)<120
        print(('Local block  ' if fresh else 'Last observed block  ')+format(h,','))
        if fresh and 'safe' in d:
            target=d['safe']
            print('Reported safe block  '+format(target,',')+'  ('+age(d['safe_read'])+')')
            if h<target:print('Gap  '+format(target-h,',')+' blocks')
            elif d.get('verified'):print('MATCH  Block hash and state root at '+format(target,','))
        if fresh and d.get('comparison'):print(d['comparison'])
        if 'checkpoint' in d:print('Last pinned checkpoint matched  '+format(d['checkpoint'],','))
    if live and d.get('notice'):print('Recent network issue  '+d['notice'])
    if PAUSED.exists():
        try:print(PAUSED.read_text().strip())
        except OSError:pass
    if not live:print('Resume with sickb start')
    if live and d.get('updated'):print('Updated '+age(d['updated'])+'  |  Data downloads this session  '+str(d.get('das',0)))
    print('Free space  %.1f GiB'%(shutil.disk_usage(ROOT).free/1024**3))

def verify_now():
    require(running(),'Start the node with sickb start first.')
    height=int(local('eth_blockNumber'),16)
    anchored(height,set())
    net=Network()
    net.request(REFERENCE,'eth_chainId',[])
    safe=net.request(REFERENCE,'eth_getBlockByNumber',['safe',False])
    check(safe,'RPC did not return a safe block.')
    goal=int(safe['number'],16)
    check(goal>=306978,'Public safe block is unexpectedly old.')
    i=min(height,goal)
    b=safe if goal==i else net.request(REFERENCE,'eth_getBlockByNumber',[hex(i),False])
    check(b and int(b['number'],16)==i,'Reference block missing.')
    pair=chain_pair(i)
    print('Local',height,'| Reported safe',goal,'| Compared',i)
    print('Local hash',pair[0])
    print('Local root',pair[1])
    require(pair==(b['hash'],b['stateRoot']),'Block hash or state root differs from the public reference.')
    print('MATCH  Hash and state root at the safe block.' if goal==i else 'MATCH  Still syncing to the safe block.')

def lockfile(path,wait=0):
    require(not path.is_symlink(),'Invalid node lock')
    handle=path.open('a+b')
    end=time.monotonic()+wait
    while True:
        try:
            fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
            return handle
        except BlockingIOError:
            if time.monotonic()>=end:
                handle.close()
                return None
            time.sleep(.1)

def running():
    f=lockfile(RUN)
    if f is None:return True
    f.close()
    return False

def file_log(log,name,limit):
    log.setLevel(logging.INFO)
    h=logging.handlers.RotatingFileHandler(ROOT/'logs'/name,maxBytes=limit,backupCount=2,encoding='utf-8')
    h.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s','%Y-%m-%d %H:%M:%S'))
    log.addHandler(h)
    log.propagate=False

def pipe_log(stream,log,saved):
    # Do not keep URLs, route tokens, peer IDs, or bulky per-message output.
    with stream:
        while True:
            line=stream.readline(8192)
            if not line:return
            t=line.decode(errors='replace').strip()
            for msg,tag,kw in [('Writing cached state to disk','saved','block'),('Loaded most recent local block','loaded','number')]:
                if msg in t:
                    match=re.search(kw+r'=([0-9,]+)',t)
                    if match:
                        n=int(match.group(1).replace(',',''))
                        saved[tag]=max(n,saved.get(tag,0))
            if ('Reading message result remotely' in t or 'created block ' in t or
                'rpc response' in t or 'Started P2P networking' in t or 'New local node record' in t):continue
            if t.startswith('INFO') and not any(s in t for s in (
                'Genesis assertion','Writing cached state','Loaded most recent','shutting down',
                'Blockchain stopped','IPC endpoint','Initializing','Chain ID','State scheme')):continue
            t=re.sub(r'(?:https?|wss?)://[^\s"\\]+','[endpoint]',t)
            t=re.sub(r'[\x00-\x1f\x7f-\x9f]',' ',t)
            log.info('%s',t[:600])

def wakelock(enable):
    cmd=shutil.which('termux-wake-lock' if enable else 'termux-wake-unlock')
    if not cmd:
        if enable:LOG.warning('Termux wake lock tool unavailable')
        return False
    try:
        sp.run([cmd],stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL,timeout=8,check=True)
        LOG.info('Requested Termux wake lock %s','on' if enable else 'off')
        return True
    except (OSError,sp.SubprocessError):
        LOG.warning('Could not change the Termux wake lock.')
        return False

def stopping():
    return STOP.is_set() or PAUSED.exists()

def wait_ready(seconds):
    until=time.monotonic()+seconds
    while not stopping() and time.monotonic()<until:
        STOP.wait(min(1,max(0,until-time.monotonic())))

# A controller killed by Android must not leave an unserved QEMU process.
# When available, ask the kernel to send this child SIGINT on parent loss.
# The guard is a separate Python process which execs QEMU, never a preexec_fn.
GUARD="""import os,signal,sys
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
    if proc.poll() is not None:return
    try:proc.send_signal(signal.SIGINT)
    except ProcessLookupError:return
    try:proc.wait(timeout=120)
    except sp.TimeoutExpired:
        LOG.warning('Nitro still shutting down after 120 seconds. Waiting for database writes.')
        proc.wait()

def cycle(net,progress,nlog):
    with relay(net) as base:
        args=nitro_cmd(base)
        command=[sys.executable,'-I','-B','-c',GUARD,str(os.getpid()),compact(node_env())]+args
        LOG.info('Starting Nitro %s. Data at ~/.sickb/data',VERSION)
        proc=sp.Popen(command,stdin=sp.DEVNULL,stdout=sp.PIPE,stderr=sp.STDOUT,
                      start_new_session=True,cwd=ROOT)
        saved={}
        reader=threading.Thread(target=pipe_log,args=(proc.stdout,nlog,saved),daemon=True)
        reader.start()
        next_disk=0
        begun=time.monotonic()
        next_heartbeat=begun+300
        try:
            while not stopping() and proc.poll() is None:
                now=time.monotonic()
                if now>=next_disk:
                    require(shutil.disk_usage(ROOT).free>=RESERVE,'Low disk space. Free at least 2 GiB, then use sickb start.')
                    next_disk=now+15
                progress.tick()
                if now>next_heartbeat:
                    LOG.info('Progress %s | local %s | safe %s | payloads %s',progress.data.get('phase'),
                             progress.data.get('height'),progress.data.get('safe'),net.das_ok)
                    next_heartbeat=now+300
                if now-progress.last_readable>1200 and now-net.last_parent>600:
                    LOG.warning('No local or parent response. Restarting the reader.')
                    break
                STOP.wait(1)
        finally:
            try:
                if proc.poll() is None:progress.save('Saving local state',True)
            finally:
                stop_child(proc)
                reader.join(timeout=5)
                if proc.returncode==0 and 'saved' in saved:
                    progress.data['height']=saved['saved']
                    LOG.info('State written through block %d',saved['saved'])
                LOG.info('Nitro exited with code %s',proc.returncode)
        return time.monotonic()-begun

def serve():
    own=lockfile(RUN,1)
    if not own:return
    signal.signal(signal.SIGTERM,lambda *_:STOP.set())
    signal.signal(signal.SIGINT,lambda *_:STOP.set())
    signal.signal(signal.SIGHUP,signal.SIG_IGN)
    nlog=logging.getLogger('sickb-nitro')
    file_log(LOG,'node.log',384*1024)
    file_log(nlog,'nitro.log',1024*1024)
    failures=0
    awake=False
    progress=None
    try:
        if stopping():return
        verify_install()
        if not NOWAKE.exists():awake=wakelock(True)
        while not stopping():
            require(shutil.disk_usage(ROOT).free>=RESERVE,'Low disk space. Free at least 2 GiB, then use sickb start.')
            net=Network()
            progress=Progress(net)
            progress.save('Launching the local node',True)
            try:
                net.parent('eth_chainId',[])
                if stopping():break
                uptime=cycle(net,progress,nlog)
            except RemoteError as exc:
                net.problem(str(exc))
                uptime=0
            except (OSError,sp.SubprocessError) as exc:
                LOG.warning('Startup or I/O issue (%s)',type(exc).__name__)
                uptime=0
            if stopping():break
            failures=0 if uptime>=600 else min(failures+1,7)
            delay=min(300,5*2**failures)
            progress.data.update(live=False,verified=False)
            progress.save('Retrying in '+str(delay)+'s. See sickb logs',True)
            LOG.warning('Waiting %s seconds before retry. Local state retained.',delay)
            wait_ready(delay)
    except LocalError as exc:
        LOG.error('%s',exc)
        write_file(PAUSED,str(exc)+'\n')
    except Exception as exc:
        LOG.exception('Controller stopped (%s)',type(exc).__name__)
        with contextlib.suppress(OSError):
            write_file(PAUSED,'Controller stopped. Check sickb logs before resuming.\n')
    finally:
        if awake:wakelock(False)
        if progress:
            progress.data.update(live=False,verified=False)
            with contextlib.suppress(Exception):progress.save('Offline',True)
        own.close()

def start(auto=False):
    if PAUSED.exists():
        if auto:return
        PAUSED.unlink()
    if running():
        if not auto:print('SickB is already running. Use sickb status.')
        return
    require(shutil.disk_usage(ROOT).free>=RESERVE,'Leave at least 2 GiB free.')
    require(MANAGER.is_file(),'Incomplete installation. Run the installer again.')
    p=sp.Popen([sys.executable,'-I','-B','-u',str(MANAGER),'_serve'],
               cwd=ROOT,start_new_session=True,stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
    until=time.monotonic()+12
    while time.monotonic()<until:
        if p.poll() is not None:break
        if running():
            time.sleep(.4)
            if running():
                if not auto:print('SickB started in the background. Use sickb status to see progress.')
                return
        time.sleep(.15)
    require(running(),'Node startup failed. Check sickb logs.')

def pause():
    if not PAUSED.exists():write_file(PAUSED,'Manual pause.\n')
    if running():print('Stopping Nitro and saving the database...',flush=True)
    end=time.monotonic()+150
    while running() and time.monotonic()<end:time.sleep(.5)
    require(not running(),'Still saving. Wait until sickb status reports Paused before restarting.')
    print('Paused. Database retained. Use sickb start to resume.')

HELP="""SickB 5016  |  Read-only full node  |  %s
  sickb status     Show local height and the last reported safe block
  sickb watch      Show progress until Ctrl+C. Sync continues
  sickb verify     Compare a local block with the public SickB RPC
  sickb logs       Recent controller and Nitro output
  sickb stop       Save and pause, including after reboot
  sickb start      Start or resume from disk
  sickb restart    Save, stop and resume
  sickb wake off   Skip the Termux wake lock. Restarts if running
  sickb wake on    Request the Termux wake lock. Restarts if running
Files stay under ~/.sickb. Local RPC uses a private node.ipc socket.
No wallet or operator credentials are needed."""%RELEASE

def main():
    os.umask(0o077)
    cmd=sys.argv[1] if len(sys.argv)>1 else 'status'
    if cmd in ('-h','help','--help'):
        print(HELP)
        return
    require(os.getuid()!=0,'Use Termux as a normal user.')
    initialize(installing=cmd=='install')
    if cmd=='_serve':return serve()
    if cmd=='status':return status()
    if cmd=='verify':return verify_now()
    if cmd=='watch':
        while True:
            if sys.stdout.isatty():print('\033[2J\033[H',end='')
            status()
            print('Ctrl+C exits the display. The node stays running.',flush=True)
            time.sleep(10)
    if cmd=='logs':
        for name in ['nitro.log','node.log']:
            file=ROOT/'logs'/name
            if file.is_file():
                print('----- '+name+' -----')
                for line in collections.deque(file.read_text(errors='replace').splitlines(),maxlen=15):
                    print(line)
        return
    if cmd not in ('install','start','stop','restart','boot','resume','wake'):
        print(HELP)
        sys.exit(2)
    if cmd in ('resume','boot') and (PAUSED.exists() or running()):return
    job=lockfile(ROOT/'action.lock',10)
    require(job is not None,'Another node action is in progress. Check sickb status.')
    with job:
        if cmd=='install':install()
        elif cmd in ('boot','resume','start'):start(auto=cmd!='start')
        elif cmd=='stop':pause()
        elif cmd=='restart':
            pause()
            start()
        elif cmd=='wake':
            require(sys.argv[2:] in (['off'],['on']),'Use sickb wake on or sickb wake off.')
            on=sys.argv[2]=='on'
            restart=running() and not PAUSED.exists()
            if restart:pause()
            if on:NOWAKE.unlink(missing_ok=True)
            else:write_file(NOWAKE,'off\n')
            print('Termux wake lock preference',sys.argv[2])
            if restart:start()

if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:sys.exit(130)
    except (LocalError,RemoteError) as exc:sys.exit('SickB: '+str(exc))
    except sp.CalledProcessError as exc:sys.exit('SickB: '+Path(exc.cmd[0]).name+' failed. Retry the installer. The database is retained.')
    except sp.TimeoutExpired:sys.exit('SickB: Command timed out. The database is retained.')
    except OSError as exc:sys.exit('SickB: '+str(exc)+'. Check free space and sickb status.')
    except (ValueError,KeyError,TypeError,tarfile.TarError):sys.exit('SickB: Invalid data. Check connectivity and the installer.')
SICKB_INSTALL_PYTHON
actual=$(sha256sum "$setup_file")
[ "${actual%% *}" = "e3cd37d7a6782243229d425f748b7a1df8bf8919edef399526142aae4e11a2e7" ] || fail 'Incomplete installer. Download it again.'
"$PREFIX/bin/python" -I -B -u "$setup_file" install
)
