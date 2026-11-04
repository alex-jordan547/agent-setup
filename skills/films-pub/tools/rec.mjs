// Enregistre un onglet Dia par screencast CDP, sur une seule connexion tenue pendant la prise.
// Usage : node rec.mjs <targetIdPrefix> <outDir>  — s'arrête quand <outDir>/STOP existe.
import fs from "node:fs"; import path from "node:path";
const [prefix, out] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true }); fs.rmSync(path.join(out, "STOP"), { force: true });
const targets = await (await fetch("http://127.0.0.1:9222/json/list")).json();
const t = targets.find((x) => x.id.startsWith(prefix)); if (!t) throw new Error("onglet introuvable");
const ws = new WebSocket(t.webSocketDebuggerUrl); let id = 0; const frames = [];
const send = (method, params = {}) => ws.send(JSON.stringify({ id: ++id, method, params }));
ws.onmessage = (m) => {
  const msg = JSON.parse(m.data);
  if (msg.method === "Page.screencastFrame") {
    const { data, metadata, sessionId } = msg.params;
    const f = `f${String(frames.length).padStart(5, "0")}.jpg`;
    fs.writeFileSync(path.join(out, f), Buffer.from(data, "base64"));
    frames.push({ f, t: metadata.timestamp }); send("Page.screencastFrameAck", { sessionId });
  }
};
await new Promise((r) => (ws.onopen = r));
send("Page.startScreencast", { format: "jpeg", quality: 92, maxWidth: 2888, maxHeight: 1966, everyNthFrame: 1 });
console.log("REC", t.id.slice(0, 8));
const timer = setInterval(() => {
  if (!fs.existsSync(path.join(out, "STOP"))) return;
  clearInterval(timer); send("Page.stopScreencast");
  setTimeout(() => { fs.writeFileSync(path.join(out, "frames.json"), JSON.stringify(frames)); console.log("frames", frames.length); ws.close(); process.exit(0); }, 400);
}, 100);
