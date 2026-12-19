/* His voice. Runs on this phone, off to the side so the app stays smooth. Nothing he says is sent anywhere.
   Engine: sherpa-onnx (Apache 2.0) with eSpeak NG pronunciation (GPL 3 or later). Voice: Piper "joe" (CC0).
   The voice files are stored as text (gzip, then base64) and unpacked here. */
const PARTS = ['v1.txt', 'v2.txt', 'v3.txt', 'v4.txt'], KEEP = 'joe-1';
const store = () => new Promise((ok, no) => { const r = indexedDB.open('a350voice', 1); r.onupgradeneeded = () => r.result.createObjectStore('f'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
async function kept(k) { try { const d = await store(); return await new Promise(ok => { const q = d.transaction('f').objectStore('f').get(k); q.onsuccess = () => ok(q.result); q.onerror = () => ok(null); }); } catch (e) { return null; } }
async function keep(k, v) { try { const d = await store(); d.transaction('f', 'readwrite').objectStore('f').put(v, k); } catch (e) {} }
async function open64(texts) { const bits = texts.map(t => { const s = atob(t), b = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) b[i] = s.charCodeAt(i); return b; }); return new Response(new Blob(bits).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }
async function get(u) { for (let i = 0; ; i++) try { const r = await fetch(u); if (!r.ok) throw new Error(u+' '+r.status); return await r.text(); } catch (e) { if (i > 2) throw e; await new Promise(r => setTimeout(r, 1500*(i+1))); } }
let tts = null;
(async () => { try {
  let data = await kept(KEEP), wasm = await kept(KEEP+'w');
  if (!data || !wasm) { let n = 0; const all = [...PARTS, 'engine.txt'], got = []; for (const u of all) { got.push(await get(u)); postMessage({ load: Math.round(++n/all.length*100) }); } data = await open64(got.slice(0, 4)); wasm = await open64(got.slice(4)); keep(KEEP, data); keep(KEEP+'w', wasm); }
  self.Module = { wasmBinary: new Uint8Array(wasm), getPreloadedPackage: () => data, locateFile: p => p, print() {}, printErr() {}, setStatus() {}, onAbort: e => postMessage({ bad: 'engine '+e }), onRuntimeInitialized() { try { tts = createOfflineTts(self.Module); postMessage({ ready: tts.sampleRate }); } catch (e) { postMessage({ bad: String(e && e.message || e) }); } } };
  importScripts('tts.js', 'main.js');
} catch (e) { postMessage({ bad: String(e && e.message || e) }); } })();
onmessage = e => { const m = e.data; try { const t = performance.now(), a = tts.generate({ text: m.text, sid: 0, speed: m.speed || 1 }); postMessage({ id: m.id, s: a.samples, rate: a.sampleRate, ms: performance.now()-t }, [a.samples.buffer]); } catch (x) { postMessage({ id: m.id, bad: String(x && x.message || x) }); } };
