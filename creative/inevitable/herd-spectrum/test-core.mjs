// Checks for the pure core of herd-spectrum.html: the HERD-SPECTRUM.md acceptance list and the five
// review cases in EVIDENCE-AND-REPLAY.md. Run from this folder: node test-core.mjs
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
const html = readFileSync(new URL('./herd-spectrum.html', import.meta.url), 'utf8');
const module = { exports: {} }; new Function('module', 'window', html.split('<script id="hs-core">')[1].split('</script>')[0])(module, {});
const C = module.exports; let passed = 0; const ok = (name, fn) => { fn(); passed++; console.log('ok  ' + name); };
const embedded = JSON.parse(html.split('<script type="application/json" id="hs-fixture">')[1].split('</script>')[0]);
const shared = JSON.parse(readFileSync(new URL('../replay/node-runner-observations.json', import.meta.url), 'utf8'));
const obs = (t, local, extra = {}) => C.normalize({ schema: 'herd-spectrum-sample/1', t, local, source: 'test', ...extra });
const session = (env, all, o = {}) => { const staleMs = o.staleMs ?? 4000, speed = o.speed ?? 1;
  return { env, samples: all.filter(s => !s.marker), events: C.buildEvents(all, staleMs, !!o.ordered), staleMs, t0: all.length ? all[0].t : 0, speed, cues: o.cues ?? null, derive: o.derive ?? true }; };
const track = (id, env, o = {}) => { const tr = C.fromFixture(shared, id, 8000); return { tr, ses: session(env, tr.samples, { staleMs: Infinity, derive: false, ordered: tr.ordered, ...o }) }; };
const at = (ses, seconds) => C.frame(ses, Math.round(seconds * 60));
const zero = () => 0, loud = t => t >= 0 ? 200 : 0, work = ev => ev.filter(e => e.kind === 'block' || e.kind === 'aggregate');

console.log('-- engine');
ok('real FFT: a 1 kHz sine lights the 1 kHz band and not the ends', () => {
  const sr = 44100, x = new Float32Array(sr); for (let i = 0; i < sr; i++) x[i] = 0.5 * Math.sin(2 * Math.PI * 1000 * i / sr);
  const e = C.analyzeBuffer(x, sr), edges = C.bandEdges(sr, 2048), row = Array.from(e.bands.subarray(30 * C.NB, 31 * C.NB)), hot = row.indexOf(Math.max(...row));
  assert.ok(edges[hot][0] * sr / 2048 <= 1000 && edges[hot][1] * sr / 2048 >= 1000, 'peak band holds 1 kHz'); assert.ok(row[hot] > 150 && row[0] < 40 && row[C.NB - 1] < 40, JSON.stringify(row));
});
const song = C.synthDemo(44100), envT = C.analyzeBuffer(song.samples, 44100), music = (t, b) => t >= 0 && t < envT.ticks ? envT.bands[t * C.NB + b] : 0;
ok('built-in track: generated identically twice, more bass after the drop than before', () => {
  const again = C.synthDemo(44100); assert.equal(again.samples.length, song.samples.length); for (let i = 0; i < song.samples.length; i += 997) assert.equal(again.samples[i], song.samples[i]);
  const mean = (ms, b) => { let s = 0; const t0 = Math.floor(ms * 0.06); for (let t = t0; t < t0 + 240; t++) s += music(t, b); return s / 240; }; assert.ok(mean(song.cues.drop + 500, 1) > mean(2000, 1) + 20);
});
const t0 = Date.UTC(2026, 0, 1), following = []; for (let i = 0; i <= 30; i++) following.push(obs(t0 + i * 1000, 1000 + i, { reference: 1000 + i }));
ok('audio silent while the node advances: EQ at rest, blocks keep arriving from the right', () => {
  const f = at(session(zero, following), 20); assert.ok(f.cells.every(c => c === 0) && f.peaks.every(p => p === 0)); assert.equal(f.node.status, 'following');
  assert.ok(f.blocks.filter(b => b.e.kind === 'block').length >= 8); assert.ok(f.blocks[0].x > f.blocks[1].x && f.blocks[0].x <= C.GATE_X, 'newest is furthest right, older ones are further left');
});
ok('node lost while music plays: nothing new enters and it says so, EQ continues', () => {
  const ses = session(loud, following.slice(0, 10).concat([obs(t0 + 10000, null, { conn: 'disconnected' })])), b = at(ses, 20);
  assert.equal(b.node.status, 'disconnected'); assert.ok(b.cells.every(c => c > 8)); assert.equal(ses.events[ses.events.length - 1].kind, 'lost'); assert.equal(b.nextMs, null);
  assert.deepEqual([b.node.sample.local, b.node.sample.checkpoint, b.node.sample.safeHash], [null, 'unknown', 'unknown'], 'verification is cleared with the connection');
});
ok('no fresh sample: status turns stale, nothing is invented', () => { const ses = session(loud, following.slice(0, 5)); assert.equal(at(ses, 7).node.status, 'following'); assert.equal(at(ses, 15).node.status, 'stale'); assert.equal(work(ses.events).length, 4); });
ok('large height difference: one truthful aggregate, never 5,000 invented blocks', () => {
  const ses = session(zero, [obs(t0, 100), obs(t0 + 2000, 5100)]); assert.deepEqual(ses.events.map(e => e.kind), ['first', 'aggregate']); const e = ses.events[1]; assert.deepEqual([e.from, e.to, e.delta, e.dt], [100, 5100, 5000, 2000]);
});
ok('height reset: explicit event and status, no continuity', () => {
  const ses = session(zero, [obs(t0, 381812), obs(t0 + 1000, 381813), obs(t0 + 2000, 104391)]); assert.deepEqual(ses.events.map(e => e.kind), ['first', 'block', 'reset']); assert.equal(at(ses, 3).node.status, 'reset');
});
ok('music never changes a counter: node state and block positions identical with and without audio', () => {
  const view = f => JSON.stringify([f.node.status, f.node.index, f.blocks.map(b => [b.e.id, b.x])]);
  for (const s of [0, 5.55, 15, 25]) assert.equal(view(at(session(music, following, { cues: song.cues }), s)), view(at(session(zero, following, { cues: song.cues }), s)));
});
ok('deterministic replay: same inputs and mapping give the same frames, in any order of asking', () => {
  const demo = seed => session(music, C.demoTelemetry(seed, song.durationMs), { cues: song.cues }), ticks = Math.floor(song.durationMs * 0.06), d1 = C.digest(demo(5016), ticks); assert.equal(C.digest(demo(5016), ticks), d1);
  const ses = demo(5016), back = [], fwd = []; for (let t = ticks - 1; t >= 0; t -= 97) back.push(C.frame(ses, t).hash); for (let t = (ticks - 1) % 97; t < ticks; t += 97) fwd.push(C.frame(ses, t).hash);
  assert.deepEqual(back.reverse(), fwd); assert.notEqual(C.digest(demo(7), ticks), d1, 'different telemetry changes the digest'); console.log('    DEMO timeline digest ' + d1 + ' over ' + ticks + ' frames');
});
ok('sample adapters: a herd-spectrum-sample/1 object and a JSON-RPC head are read, anything else is refused', () => {
  const s = obs('2026-12-09T21:24:20Z', 381812, { reference: 381820, safeLocal: 381700, safeRef: 381700, safeHash: 'match', checkpoint: 'match' });
  assert.deepEqual([s.t, s.local, s.reference, s.safe, s.safeHash, s.checkpoint, s.conn], [Date.parse('2026-12-09T21:24:20Z'), 381812, 381820, 'covered', 'match', 'match', 'ok']);
  assert.equal(C.normalize({ jsonrpc: '2.0', id: 1, result: '0x5d374' }, 'RPC', 5).local, 381812); assert.equal(C.normalize({ jsonrpc: '2.0', id: 1, error: { code: -32000 } }, 'RPC', 5), null);
  assert.equal(C.normalize({ schema: 'something-else/1', local: 5 }), null); assert.equal(C.normalize({ hello: 1 }), null); assert.equal(obs('not a time', 5), null);
});

console.log('-- shared fixture, review cases of EVIDENCE-AND-REPLAY.md');
ok('the fixture inside the page is the shared fixture, value for value', () => { assert.deepEqual(embedded, shared); assert.equal(shared.tracks.reduce((n, t) => n + t.observations.length, 0), 32); });
ok('case 1, December 6 with silence and with audio: same three rows at 0, 17 and 50 s; parent change with zero height change; +1,031', () => {
  const a = track('dec06-lid-resume', zero), b = track('dec06-lid-resume', music);
  assert.deepEqual(a.tr.samples.map(s => s.t - a.tr.samples[0].t), [0, 17000, 50000]);
  for (const s of [0, 16.9, 17, 49.9, 50, 55]) { const x = at(a.ses, s), y = at(b.ses, s); assert.equal(x.node.index, y.node.index); assert.deepEqual(x.blocks.map(v => [v.e.id, v.x]), y.blocks.map(v => [v.e.id, v.x])); }
  assert.deepEqual([at(a.ses, 0).node.index, at(a.ses, 16.9).node.index, at(a.ses, 17).node.index, at(a.ses, 49.9).node.index, at(a.ses, 50).node.index], [0, 0, 1, 1, 2]);
  assert.deepEqual(a.ses.events.map(e => e.kind), ['parent', 'first', 'parent', 'quiet', 'aggregate']); assert.deepEqual([a.ses.events[0].parent, a.ses.events[2].parent], ['lost', 'ok']);
  assert.equal(at(a.ses, 5).node.status, 'parent_lost'); const agg = a.ses.events[4]; assert.deepEqual([agg.delta, agg.t - a.ses.t0], [1031, 50000]); assert.equal(work(a.ses.events).length, 1);
  assert.ok(at(b.ses, 40).cells.some(c => c > 0) && at(a.ses, 40).cells.every(c => c === 0), 'audio changes the spectrum and only the spectrum');
});
ok('case 2, audio over a gap: EQ responds, nothing enters between observations, last-observed age is carried', () => {
  const { ses } = track('dec09-migrated-lifecycle', loud, { speed: 60 }), f = at(ses, 20);   // 20 min into the 37 min before the second observation
  assert.ok(f.cells.every(c => c > 8)); assert.equal(f.node.index, 0); assert.equal(f.node.age, 20 * 60 * 1000); assert.equal(f.blocks.length, 0, 'the lane is empty: the first observation scrolled away and nothing replaced it'); assert.equal(f.lastEvent.kind, 'first'); assert.ok(f.nextMs > f.mediaMs);
  assert.deepEqual(ses.events.map(e => e.kind), ['first', 'quiet', 'aggregate']); assert.equal(ses.events[2].delta, 101);
});
ok('case 3, December 3 at 1x and compressed, then seeking back: same rows for the same source time; no work from repeats or trackers', () => {
  const one = track('dec03-genesis-reconstruction', zero), fast = track('dec03-genesis-reconstruction', zero, { speed: 128 });
  for (const k of [0, 1, 500, 1230, 1231, 2250, 2800, 3610]) { const a = C.frame(one.ses, 128 * k), b = C.frame(fast.ses, k); assert.equal(a.nodeT, b.nodeT); assert.equal(a.node.index, b.node.index); assert.equal(a.lastEvent.id, b.lastEvent.id); }
  const h = C.frame(fast.ses, 2800).hash; C.frame(fast.ses, 3600); C.frame(fast.ses, 10); assert.equal(C.frame(fast.ses, 2800).hash, h, 'a seek back gives the same frame');
  assert.deepEqual(one.ses.events.map(e => e.kind), ['marker', 'marker', 'first', 'marker', 'marker', 'aggregate', 'marker', 'marker', 'marker', 'marker', 'first', 'marker', 'block', 'marker', 'marker', 'marker', 'aggregate']);
  assert.deepEqual(work(one.ses.events).map(e => [e.kind, e.to, e.delta ?? 1]), [['aggregate', 111117, 111117], ['block', 111118, 1], ['aggregate', 366673, 255555]]);
  assert.equal(one.ses.events[10].after, 'loaded', 'the 111,117 reloaded after the restart is a baseline, not work');
  assert.ok(one.ses.events.every(e => e.to !== 306979 && e.to !== 306978), 'the tracker count 306,979 never becomes a block'); assert.ok(one.tr.samples.every(s => s.checkpoint === 'unknown'), 'no time is given to the checkpoint match');
});
ok('case 4, final Windows 0.1.0 and migration frames: reported matches, rounded progress, gaps of 13 and 80; pending safe comparison kept', () => {
  const a = track('dec07-windows-fresh-install', zero), b = track('dec09-migration', zero), fa = at(a.ses, 4 * 8 + 1).node.sample, fb = at(b.ses, 9).node.sample, early = at(b.ses, 1).node.sample;
  assert.deepEqual([fa.reference - fa.local, fa.percent, fa.safe, fa.safeHash, fa.checkpoint], [13, '100.00', 'covered', 'match', 'match']);
  assert.deepEqual([fb.reference - fb.local, fb.percent, fb.safe, fb.safeHash, fb.checkpoint], [80, '99.98', 'covered', 'match', 'match']);
  assert.deepEqual([early.safe, early.safeHash, early.checkpoint], ['catching_up', 'pending', 'match']); assert.equal(at(a.ses, 33).node.status, 'observed', 'the engine adds no state of its own to a published record');
  assert.ok(a.ses.events.concat(b.ses.events).every(e => e.dt === null || e.dt === undefined), 'order-only sequences carry no time between observations'); assert.match(fb.detail, /16 s window: \+782 local blocks, \+782 safe blocks/);
});
ok('case 5, fresh install to the final restart sample: reported reset at 104,391, match badges cleared, the record ends there', () => {
  const { ses, tr } = track('dec09-fresh-install-and-restart', zero, { speed: 15 }), first = at(ses, 1), last = at(ses, 49), later = at(ses, 60);
  assert.deepEqual([first.node.sample.local, first.node.sample.safeHash, first.node.sample.checkpoint], [381812, 'match', 'match']);
  assert.deepEqual([last.node.status, last.node.sample.local, last.node.sample.safeHash, last.node.sample.checkpoint], ['reset', 104391, 'unknown', 'unknown']);
  assert.deepEqual(ses.events.map(e => e.kind), ['first', 'reset']); assert.deepEqual([ses.events[1].from, ses.events[1].to], [381812, 104391]); assert.equal(work(ses.events).length, 0);
  assert.equal(later.nextMs, null); assert.equal(later.node.index, tr.samples.length - 1); assert.match(last.node.sample.recorded, /genesis reset/);
});

console.log('-- review findings of HERD-SPECTRUM-REVIEW-95c9b68.md that live in the core (the others are in test-page.mjs)');
ok('finding 3: a disconnect or a reset ends the segment; earlier work cues leave the frame, the transition stays', () => {
  const ses = session(zero, [obs(t0, 100), obs(t0 + 2000, 110), obs(t0 + 3000, null, { conn: 'disconnected' }), obs(t0 + 6000, 80), obs(t0 + 8000, 90), obs(t0 + 9000, 70)], { staleMs: 90000 });
  const kinds = s => at(ses, s).blocks.map(b => b.e.kind), cue = s => at(ses, s).blocks.filter(b => b.e.kind === 'aggregate').map(b => [b.e.delta, b.x]);
  assert.deepEqual(ses.events.map(e => e.kind), ['first', 'aggregate', 'lost', 'first', 'aggregate', 'reset']);
  assert.deepEqual(cue(2.5), [[10, C.GATE_X - 60]], 'before the disconnect the +10 is on its way left');
  assert.deepEqual(kinds(3), ['lost', 'first']); assert.deepEqual(kinds(4), ['lost', 'first']); assert.deepEqual(cue(4), [], 'at 3 s and one second later there is no +10 under CONNECTION LOST');
  assert.deepEqual(cue(8.5), [[10, C.GATE_X - 60]], 'only the advance after reconnecting is drawn'); assert.deepEqual(kinds(9), ['reset', 'first', 'lost', 'first']); assert.deepEqual(cue(10), [], 'neither +10 is drawn beside HEIGHT RESET');
  assert.notEqual(at(ses, 2.9).hash, at(ses, 3).hash);
});
ok('finding 5: every displayed node field changes the frame state and the timeline digest', () => {
  const one = extra => session(zero, [C.sample({ t: t0, local: 100, source: 'control', ...extra })], { staleMs: Infinity, derive: false }), base = one({ safeHash: 'match', checkpoint: 'match' });
  const state = ses => C.frame(ses, 0).hash, dig = ses => C.digest(ses, 360);
  assert.equal(state(base), state(one({ safeHash: 'match', checkpoint: 'match' }))); assert.equal(dig(base), dig(one({ safeHash: 'match', checkpoint: 'match' })));
  const opposite = one({ safeHash: 'mismatch', checkpoint: 'mismatch' }); assert.notEqual(state(base), state(opposite)); assert.notEqual(dig(base), dig(opposite));
  const changes = { safeHash: 'pending', checkpoint: 'unknown', safe: 'covered', parent: 'lost', percent: '99.98', remaining: 7, reference: 113, source: 'another source', recorded: 'another record', detail: 'another detail' };
  for (const k of Object.keys(changes)) { const other = one({ safeHash: 'match', checkpoint: 'match', [k]: changes[k] }); assert.notEqual(state(base), state(other), k + ' changes the frame state'); assert.notEqual(dig(base), dig(other), k + ' changes the digest'); }
  for (const k of ['conn', 'safe', 'safeHash', 'checkpoint', 'parent', 'percent', 'remaining', 'source']) assert.ok(C.HASHED_FIELDS.includes(k));
  const a = session(zero, [obs(t0, 100), obs(t0 + 1000, 105)]), b = session(zero, [obs(t0, 101), obs(t0 + 1000, 105)]); assert.notEqual(dig(a), dig(b), 'a different starting height of an aggregate changes the digest');
  assert.notEqual(dig(base), dig({ ...base, speed: 2 }), 'the stated speed is covered');
});
console.log(passed + ' checks passed');
