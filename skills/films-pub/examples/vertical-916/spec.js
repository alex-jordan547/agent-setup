// spec.js (vertical): the same film as spec169.js (voice, text, timing, sound) on a tall stage rendered at 1080x1920.
// The Web App footage covers the tall frame, so it shows a third of the screen's width (WIN), full height: each seg's
// crop is centred on its focus point (f), which keeps the requirements, panels and buttons the shot is about readable.
import base from './spec169.js';
import { Footage } from './blocks.js';

const WIN = 1920 / (3413 * 2888 / 1624);
const fxOf = c => Math.min(1, Math.max(0, (c - WIN / 2) / (1 - WIN)));
const tall = ([S, k0, k1, o]) => S !== Footage ? [S, k0, k1, o]
  : [S, k0, k1, { ...o, segs: o.segs.map(s => ({ ...s, fx: fxOf(s.f ? s.f[0] : s.fx ?? .5) })) }];
// the logo holds at most 4.4 s: in a tall frame it changes too little to count as moving, and finish.py excludes 4.5 s
const logoAt = base.scenes[base.scenes.length - 1][1], beats = Math.min(base.beats, logoAt + 4.4 * base.bpm / 60);
export default { ...base, title: base.title + ' (9x16)', height: 3413, beats, scenes: base.scenes.map(([S, k0, k1, o], i, a) => tall([S, k0, i === a.length - 1 ? beats : k1, o])) };
