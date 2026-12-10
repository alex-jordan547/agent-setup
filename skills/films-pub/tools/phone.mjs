// phone.mjs <onglet> <dossier des prises> <prise.mjs> : filme un onglet Dia en taille téléphone (émulation 432x768, 9:16).
// Une seule connexion tient l'émulation, le screencast et les gestes : les images sortent à la taille émulée ×2,5 (1080x1920).
// Le screencast sort à la densité RÉELLE de l'écran de la fenêtre (écran externe 1080p = ×1), pas à celle émulée.
// REC_SHOTS=1 filme par captures enchaînées (Page.captureScreenshot), qui suivent la densité émulée (~28 i/s en 3200x1800).
// Format bureau net (16:9) : REC_SHOTS=1 REC_W=1600 REC_H=900 REC_DPR=2 REC_MOBILE=0 → images 3200x1800, quelle que soit la fenêtre.
// La prise est un module `export default async (a) => {...}` : a.nav, a.ev, a.tap(expr | null, {at}), a.press(expr, ms),
// a.type, a.scroll(y, ms), a.start(nom) / a.stop() (prise take-<nom>/ + frames.json pour encode.sh), a.guard(), a.shot.
// L'émulation tombe quand le script se termine : un panneau mobile (feuille, menu) se ferme, tout faire dans la même prise.
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [prefix, outRoot, scriptPath] = process.argv.slice(2);
const W = +(process.env.REC_W || 432), H = +(process.env.REC_H || 768), DPR = +(process.env.REC_DPR || 2.5), MOBILE = process.env.REC_MOBILE !== "0", SHOTS = process.env.REC_SHOTS === "1";
const targets = await (await fetch("http://127.0.0.1:9222/json/list")).json();
const tg = targets.find((x) => x.id.startsWith(prefix)); if (!tg) throw new Error("tab not found");
const ws = new WebSocket(tg.webSocketDebuggerUrl); let id = 0; const pend = new Map(); const waiters = [];
let rec = null;
const send = (method, params = {}) => new Promise((r, j) => { const i = ++id; pend.set(i, (m) => m.error ? j(new Error(method + ": " + m.error.message)) : r(m.result)); ws.send(JSON.stringify({ id: i, method, params })); });
ws.onmessage = (m) => {
  const msg = JSON.parse(m.data);
  if (msg.id && pend.has(msg.id)) { pend.get(msg.id)(msg); pend.delete(msg.id); return; }
  if (msg.method === "Page.screencastFrame") {
    const { data, metadata, sessionId } = msg.params;
    ws.send(JSON.stringify({ id: ++id, method: "Page.screencastFrameAck", params: { sessionId } }));
    if (!rec) return;
    const f = `f${String(rec.frames.length).padStart(5, "0")}.jpg`;
    fs.writeFileSync(path.join(rec.dir, f), Buffer.from(data, "base64")); rec.frames.push({ f, t: metadata.timestamp });
  }
  for (const w of waiters.splice(0)) if (!w(msg)) waiters.push(w);
};
await new Promise((r) => (ws.onopen = r));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
await send("Page.enable"); await send("Runtime.enable");
await send("Page.bringToFront");
await send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: DPR, mobile: MOBILE });
const ev = async (expr) => { const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error("eval: " + (r.exceptionDetails.exception?.description || r.exceptionDetails.text)); return r.result.value; };
const api = {
  sleep, ev, send,
  async nav(url, extra = 1500) { const done = new Promise((r) => waiters.push((m) => m.method === "Page.loadEventFired" ? (r(), true) : false)); await send("Page.navigate", { url }); await done; await sleep(extra); },
  // centre of the element the expression returns, after scrolling it into view (instant)
  async xy(find, block = "nearest") { const v = await ev(`(()=>{const x=(${find});if(!x)return null;x.scrollIntoView({block:'${block}'});const r=x.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()`); if (!v) throw new Error("not found: " + find); return v; },
  // en mode captures, une capture entre l'appui et le relâchement le transforme en appui long que la Web App EA ignore : pause
  async hold(fn) { const r = rec; if (!SHOTS || !r) return fn(); r.paused = true; await r.cur; try { return await fn(); } finally { r.paused = false; } },
  async tap(find, o = {}) { const [x, y] = o.at || await api.xy(find, o.block); await send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await api.hold(async () => { await send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 }); await sleep(o.down ?? 90); await send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 }); }); },
  async press(find, ms) { const [x, y] = await api.xy(find); await send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 }); await sleep(ms); await send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 }); },
  async type(text) { await send("Input.insertText", { text }); },
  // eased scroll of the page (or of the element the expression returns) to y over ms
  async scroll(to, ms, el = "document.scrollingElement") { await ev(`new Promise(res=>{const e=(${el});const a=e.scrollTop,b=${to},t0=performance.now();const f=t=>{const u=Math.min(1,(t-t0)/${ms});const k=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;e.scrollTop=a+(b-a)*k;u<1?setTimeout(()=>f(performance.now()),16):res(e.scrollTop)};f(performance.now())})`); },
  async guard() { const v = await api.visible(); if (v !== "visible") throw new Error("tab hidden: take aborted"); },
  async start(name) {
    await send("Page.bringToFront"); await sleep(300); await api.guard(); const dir = path.join(outRoot, "take-" + name); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); rec = { name, dir, frames: [] };
    if (SHOTS) { const r = rec; r.loop = (async () => { while (!r.done) { if (r.paused) { await sleep(4); continue; } const t0 = Date.now(); r.cur = send("Page.captureScreenshot", { format: "jpeg", quality: 90, optimizeForSpeed: true }).catch(() => null); const s = await r.cur; r.cur = null; if (!s) continue; const f = `f${String(r.frames.length).padStart(5, "0")}.jpg`; fs.writeFileSync(path.join(r.dir, f), Buffer.from(s.data, "base64")); r.frames.push({ f, t: (t0 + Date.now()) / 2000 }); } })(); }
    else await send("Page.startScreencast", { format: "jpeg", quality: 92, maxWidth: Math.round(W * DPR), maxHeight: Math.round(H * DPR), everyNthFrame: 1 });
    await sleep(300);
  },
  async stop() { await sleep(200); const r = rec; if (SHOTS) { r.done = true; await r.loop; } else await send("Page.stopScreencast"); rec = null; fs.writeFileSync(path.join(r.dir, "frames.json"), JSON.stringify(r.frames)); console.log("take", r.name, r.frames.length, "frames"); },
  async shot(file) { const s = await send("Page.captureScreenshot", { format: "jpeg", quality: 90 }); fs.writeFileSync(file, Buffer.from(s.data, "base64")); },
  async visible() { return ev("document.visibilityState"); },
};
try { const mod = await import(pathToFileURL(path.resolve(scriptPath)).href); await mod.default(api); }
catch (e) { console.error("ERR", e.message); if (rec) await api.stop().catch(() => {}); process.exitCode = 1; }
finally { await send("Emulation.clearDeviceMetricsOverride").catch(() => {}); ws.close(); setTimeout(() => process.exit(), 200); }
