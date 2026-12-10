// Regression checks for the page logic of herd-spectrum.html (the script that owns modes, audio, LIVE polling and
// drawing). The real page script runs here against a small stand-in for the browser: elements, a canvas that records
// the text it is asked to draw, clocks the test moves by hand, and a fetch whose replies the test releases one by one.
// Each check is named for the review finding it guards (HERD-SPECTRUM-REVIEW-95c9b68.md). Run: node test-page.mjs
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
const html = readFileSync(new URL('./herd-spectrum.html', import.meta.url), 'utf8');
const scripts = [...html.matchAll(/<script(?![^>]*application\/json)[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const fixtureText = html.split('<script type="application/json" id="hs-fixture">')[1].split('</script>')[0];
const coreModule = { exports: {} }; new Function('module', 'window', scripts[0])(coreModule, {}); const C = coreModule.exports;

function boot() {
  const els = new Map(), texts = [], fetches = [], intervals = new Map(), sources = [], clock = { perf: 1000, wall: Date.UTC(2026, 11, 10) }; let raf = null, nextId = 1;
  const el = id => { if (!els.has(id)) { const on = {}, e = { id, value: '', checked: false, hidden: false, dataset: {}, attrs: {}, options: [], files: [], _text: '',
      addEventListener(t, fn) { (on[t] = on[t] || []).push(fn); }, fire(t) { return Promise.all((on[t] || []).map(fn => fn({ target: e, preventDefault() {} }))); },
      setAttribute(k, v) { e.attrs[k] = v; }, appendChild(c) { e.options.push(c); if (e.options.length === 1) e.value = c.value; }, click() {},
      getContext: () => new Proxy({}, { set: () => true, get: (_, p) => p === 'measureText' ? () => ({ width: 60 }) : p === 'createLinearGradient' ? () => ({ addColorStop() {} }) : p === 'fillText' ? s => { texts.push(String(s)); } : () => {} }) };
      Object.defineProperty(e, 'textContent', { get: () => e._text, set(v) { e._text = String(v); if (v === '') e.options.length = 0; } }); els.set(id, e); } return els.get(id); };
  for (const m of html.matchAll(/<select[^>]*\bid="([^"]+)"[^>]*>\s*<option value="([^"]*)"/g)) el(m[1]).value = m[2];
  for (const m of html.matchAll(/<input[^>]*\bid="([^"]+)"[^>]*>/g)) { const v = /\bvalue="([^"]*)"/.exec(m[0]); if (v) el(m[1]).value = v[1]; if (/\schecked/.test(m[0])) el(m[1]).checked = true; }
  el('hs-fixture').textContent = fixtureText;
  class FakeAudioContext { constructor() { this.state = 'running'; this.sampleRate = 44100; this.destination = {}; } resume() {}
    createGain() { return { gain: { value: 1 }, connect() {} }; } createAnalyser() { return { connect() {}, getByteFrequencyData(a) { a.fill(120); } }; } createMediaElementSource() { return { connect() {} }; }
    createBuffer(ch, len, sr) { const d = new Float32Array(len); return { duration: len / sr, length: len, sampleRate: sr, numberOfChannels: ch, getChannelData: () => d }; }
    createBufferSource() { const n = { offset: null, stopped: false, connect() {}, disconnect() {}, start(_, off) { n.offset = off; sources.push(n); }, stop() { n.stopped = true; } }; return n; }
    decodeAudioData(data) { return Promise.resolve(data.decoded); } }
  class FakeAudio { constructor() { this.paused = true; } play() { this.paused = false; return Promise.resolve(); } pause() { this.paused = true; } }
  class FakeURL extends URL { static createObjectURL() { return 'blob:local'; } static revokeObjectURL() {} }
  class FakeDate extends Date { static now() { return clock.wall; } }
  const window = { HerdCore: C, AudioContext: FakeAudioContext, matchMedia: () => ({ matches: false, addEventListener() {} }) };
  const document = { getElementById: el, createElement: () => ({ value: '', textContent: '', click() {} }), addEventListener() {} };
  const fetch = (url, opts) => new Promise((resolve, reject) => fetches.push({ url, signal: opts.signal, answer: head => resolve({ ok: true, json: async () => ({ jsonrpc: '2.0', id: 1, result: '0x' + head.toString(16) }) }), fail: () => reject(new Error('refused')) }));
  new Function('window', 'document', 'performance', 'requestAnimationFrame', 'fetch', 'URL', 'Audio', 'Date', 'setInterval', 'clearInterval', 'setTimeout', 'clearTimeout', scripts[1])(
    window, document, { now: () => clock.perf }, fn => { raf = fn; }, fetch, FakeURL, FakeAudio, FakeDate, fn => { intervals.set(nextId, fn); return nextId++; }, id => { intervals.delete(id); }, () => 0, () => {});
  const hs = window.herdSpectrum, settle = () => new Promise(r => setImmediate(r));
  return { hs, st: hs.state, el, texts, fetches, intervals, sources, settle,
    advance(ms) { clock.perf += ms; clock.wall += ms; const fn = raf; raf = null; fn(clock.perf); },
    async change(id, value) { if (value !== undefined) { if (typeof value === 'boolean') el(id).checked = value; else el(id).value = value; } await Promise.all([el(id).fire('change'), el(id).fire('input')]); await settle(); },
    async click(id) { await el(id).fire('click'); await settle(); },
    async file(id, f) { el(id).files = [f]; await el(id).fire('change'); await settle(); },
    drawn(tick) { texts.length = 0; if (tick !== undefined) hs.seekTick(tick); else hs.seekTick(hs.state.tick); return texts.slice(); },
    lit: tick => hs.frame(tick).cells.filter(c => c > 0).length };
}
const tone = (() => { const sr = 22050, n = sr * 60, d = new Float32Array(n); for (let i = 0; i < n; i++) d[i] = 0.5 * Math.sin(2 * Math.PI * 440 * i / sr);
  return { name: 'tone.wav', arrayBuffer: async () => ({ decoded: { duration: 60, length: n, sampleRate: sr, numberOfChannels: 1, getChannelData: () => d } }) }; })();
const recording = (name, rows) => ({ name, text: async () => rows.map(r => JSON.stringify({ schema: 'herd-spectrum-sample/1', ...r })).join('\n') });
const at = s => new Date(Date.UTC(2026, 0, 1) + s * 1000).toISOString();
let passed = 0; const ok = async (name, fn) => { await fn(); passed++; console.log('ok  ' + name); };
const live = async url => { const p = boot(); await p.click('m-live'); p.el('live-url').value = url; await p.click('live-go'); return p; };

await ok('finding 1: a LIVE reply released after switching to REPLAY does not enter the recording', async () => {
  const p = await live('http://a.test/'); assert.equal(p.fetches.length, 1);
  await p.click('m-replay'); await p.change('rec', 'fx:dec06-lid-resume'); const before = p.drawn(52 * 60), banner = p.el('b-text').textContent;
  assert.ok(before.includes('END OF RECORD')); assert.equal(p.st.all.length, 3);
  p.fetches[0].answer(800000); await p.settle(); const after = p.drawn();
  assert.equal(p.st.all.length, 3); assert.equal(p.st.events.length, 5); assert.ok(after.includes('END OF RECORD') && !after.includes('OBSERVED')); assert.deepEqual(after, before); assert.equal(p.el('b-text').textContent, banner); assert.equal(p.fetches[0].signal.aborted, true, 'the pending request was also aborted on the mode change'); assert.equal(p.intervals.size, 0, 'and polling stopped');
  const q = await live('http://a.test/'); await q.click('m-demo'); const n = q.st.all.length; q.fetches[0].fail(); await q.settle(); assert.equal(q.st.all.length, n); assert.ok(!/no answer/.test(q.el('b-text').textContent));
});
await ok('finding 1: after an endpoint change the old endpoint cannot answer; no difference is drawn across two sources', async () => {
  const p = await live('http://a.test/'); p.el('live-url').value = 'http://b.test/'; await p.click('live-go'); assert.equal(p.fetches.length, 2);
  p.fetches[1].answer(120); await p.settle(); p.fetches[0].answer(800000); await p.settle(); p.texts.length = 0; p.advance(500); assert.ok(p.texts.includes('#120'));
  assert.deepEqual(p.st.all.map(s => [s.local, s.source]), [[120, 'RPC head from b.test']]); assert.deepEqual(p.st.events.map(e => e.kind), ['first']); assert.ok(!p.texts.some(t => /799,880|800,000/.test(t)));
});
await ok('finding 1: replies of one subscription are used in the order asked; a late older reply or failure is dropped', async () => {
  const p = await live('http://a.test/'); [...p.intervals.values()][0](); [...p.intervals.values()][0](); assert.equal(p.fetches.length, 3);
  p.fetches[1].answer(500); await p.settle(); p.fetches[0].answer(400); await p.settle(); assert.deepEqual(p.st.all.map(s => s.local), [500]);
  p.fetches[2].answer(503); await p.settle(); [...p.intervals.values()][0](); p.fetches[3].answer(504); await p.settle(); assert.deepEqual(p.st.events.map(e => e.kind), ['first', 'aggregate', 'block']);
  const q = await live('http://a.test/'); [...q.intervals.values()][0](); q.fetches[1].answer(9); await q.settle(); q.fetches[0].fail(); await q.settle(); assert.deepEqual(q.st.events.map(e => e.kind), ['first']); assert.ok(!/no answer/.test(q.el('b-text').textContent));
});
await ok('finding 2: changing the audio source during REPLAY keeps playing at the same frame with the same observations', async () => {
  const p = boot(); await p.click('m-replay'); await p.change('rec', 'fx:dec06-lid-resume'); await p.change('audio-src', 'file'); await p.file('audio-file', tone);
  await p.click('play'); p.advance(52000); assert.equal(p.st.tick, 3120); assert.equal(p.hs.frame(p.st.tick).node.sample.local, 375339); assert.ok(p.lit(p.st.tick) > 0);
  await p.change('audio-src', 'synth');
  assert.equal(p.st.playing, true); assert.equal(p.st.tick, 3120); assert.equal(p.hs.frame(p.st.tick).node.sample.local, 375339); assert.equal(p.st.all.length, 3); assert.ok(Math.abs(p.sources.at(-1).offset - 52) < 0.02, 'the new source starts at the playhead');
  p.advance(1000); assert.equal(p.st.tick, 3180); assert.ok(p.lit(p.st.tick) > 0); assert.equal(p.el('play').textContent, 'Pause');
  await p.change('cues', 'none'); await p.change('audio-on', false); await p.change('audio-on', true); await p.file('audio-file', tone); p.advance(500); assert.equal(p.st.tick, 3210); assert.equal(p.hs.frame(p.st.tick).node.sample.local, 375339);
  const d = boot(); d.hs.seekTick(31 * 60); const head = d.hs.frame(1860).node.sample.local, n = d.st.all.length; await d.change('audio-src', 'file'); assert.equal(d.st.tick, 1860); assert.equal(d.hs.frame(1860).node.sample.local, head); assert.equal(d.st.all.length, n);
});
await ok('finding 2: changing the audio source during LIVE keeps the samples, the clock and the subscription', async () => {
  const p = await live('http://a.test/'); p.fetches[0].answer(700); await p.settle(); p.advance(5000); [...p.intervals.values()][0](); p.fetches[1].answer(701); await p.settle();
  const t0 = p.st.t0, tick = p.st.tick; await p.click('play'); assert.equal(p.el('play').textContent, 'Stop audio');
  await p.change('audio-src', 'file'); await p.file('audio-file', tone); await p.change('audio-src', 'synth');
  assert.deepEqual(p.st.all.map(s => s.local), [700, 701]); assert.equal(p.st.t0, t0); assert.equal(p.st.tick, tick); assert.equal(p.intervals.size, 1); assert.equal(p.el('play').textContent, 'Stop audio');
  p.advance(5000); [...p.intervals.values()][0](); assert.equal(p.fetches.length, 3); p.fetches[2].answer(702); await p.settle(); assert.deepEqual(p.st.events.map(e => e.kind), ['first', 'block', 'block']);
});
await ok('finding 3: work cues are not drawn after a disconnect or a reset; the transition stays', async () => {
  const p = boot(); await p.click('m-replay');
  await p.file('rec-file', recording('control.jsonl', [{ t: at(0), local: 100 }, { t: at(2), local: 110 }, { t: at(3), conn: 'disconnected' }, { t: at(6), local: 80 }, { t: at(8), local: 90 }, { t: at(9), local: 70 }]));
  assert.equal(p.st.speed, 1); assert.ok(p.drawn(2 * 60 + 30).includes('+10'));
  for (const s of [3, 4, 5]) { const t = p.drawn(s * 60); assert.ok(!t.includes('+10'), 'no +10 at ' + s + ' s'); assert.ok(t.includes('CONNECTION LOST')); }
  assert.ok(p.drawn(8 * 60 + 30).includes('+10'), 'the advance after reconnecting is drawn until the reset');
  for (const s of [9, 10]) { const t = p.drawn(s * 60); assert.ok(!t.includes('+10'), 'no +10 at ' + s + ' s'); assert.ok(t.includes('HEIGHT RESET') && t.includes('90 → 70') && t.includes('CONNECTION LOST')); }
});
await ok('finding 4: with audio switched off the EQ rests on every frame, also after seeking back; captions agree', async () => {
  const p = boot(); await p.click('m-replay'); await p.change('audio-src', 'file'); await p.file('audio-file', tone); p.hs.seekTick(30 * 60); assert.ok(p.lit(30 * 60) > 0);
  await p.change('audio-on', false); const t = p.drawn(10 * 60);
  for (const s of [0, 10, 12, 30, 45]) assert.equal(p.lit(s * 60), 0, 'lit cells at ' + s + ' s'); assert.ok(t.includes('AUDIO OFF, EQ AT REST')); assert.match(p.el('b-text').textContent, /Audio off, EQ at rest/); assert.equal(p.el('audio-on').checked, false);
  const n = p.sources.length; await p.click('play'); p.advance(2000); assert.equal(p.sources.length, n, 'nothing is played while audio is off'); assert.equal(p.lit(p.st.tick), 0);
  await p.change('audio-on', true); assert.equal(p.sources.length, n + 1, 'playback resumes at the playhead'); assert.ok(p.lit(12 * 60) > 0); assert.ok(p.drawn().some(x => /FFT OF LOCAL FILE/.test(x)));
});
await ok('finding 5: opposite verification results give a different frame state and a different timeline digest', async () => {
  const run = async v => { const p = boot(); await p.click('m-replay'); await p.change('audio-src', 'file'); await p.file('rec-file', recording('one.jsonl', [{ t: at(0), local: 100, safeHash: v, checkpoint: v }])); p.drawn(0); await p.click('verify'); assert.match(p.el('verify-note').textContent, /^Identical twice: 360 frames/); return [p.el('frame-info').textContent, p.el('verify-note').textContent]; };
  const a = await run('match'), b = await run('mismatch'), a2 = await run('match'); assert.deepEqual(a, a2); assert.notEqual(a[0], b[0]); assert.notEqual(a[1], b[1]);
});
console.log(passed + ' checks passed');
