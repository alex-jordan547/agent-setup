// spec.js: Farut, the explainer film. "What is Farut for?" answered by the product itself: a five-minute visit to the
// FC 27 Web App that lasts an hour, then seven problems, each shown in grey with its card (PROBLEM 0n / 07) and each
// fixed in colour by Farut, on the user's own Web App (Dia, 2026-11-02 and 2026-11-03, club name and username blurred,
// the menu entries listed in references/prive.md covered or kept out of frame: club shots stay on the grid).
// Shared by the English and French versions: every time comes from timeline.js (tools/layout4.py, from the voice takes),
// every word on screen and the spoken word it lands on from lang.js. Music: "Sport" by Sub_Clair, 120 BPM, cut to length
// by tools/bed4.py, muffled under each problem and opened on each fix.
import { Words, Hero, Logo, Footage, Chapter } from './blocks.js';
import { VO_LINES, VO_CAPTIONS } from './vo.js';
import { T, WT, WE } from './timeline.js';
import { AN, TX } from './lang.js';
import { chunk } from './captions.js';

const b = s => +(s * 2).toFixed(3);                        // seconds to beats (120 BPM)
const a = n => { const [l, i, d] = AN[n]; return WT[l][i] + (d || 0); };   // the spoken word a slam lands on, in seconds
const ab = n => b(a(n));
const RED = '#FF4D4D';
// focus points (0-1 of the 16:9 crop): SBC requirements, the Farut SBC button, the pitch; pumpkin panel; album; bulk list
const REQ = [.8, .32], BTN = [.8, .66], PITCH = [.38, .45];
const EST = [.37, .735], MAX = [.58, .31], BUY = [.705, .746], SPENT = [.32, .74], SENT = [.9, .04];
const GRADES = [.3, .21], PLAN = [.3, .31], TABLE = [.45, .45], RESELL = [.71, .72];
const MARKET = [.5, .55], NET = [.37, .72];
const CLICK = .4, LAND = 2.7;                              // the fill rush: click .4 s in, the cards land 2.3 s later
const MOVE = { push: .2, pan: 380 };
const low = { y: 905, size: 150 };
const W_ = (n, c) => [ab(n), TX[n], c];                    // a footage slam on its spoken word
const off = n => [ab(n), null];

// a chapter: the card, then the problem in grey (muffled music), then the fix in colour from the hit
function chapter(k, prob, fix, next) {
  const ch = T[`CH${k}`], pb = T[`PB${k}`], hit = T[`HIT${k}`], live = { liveAt: [1500, 116] };
  const out = [[Chapter, b(ch), b(prob ? pb : hit), { n: k, of: 7, kicker: TX.kicker, title: TX.chapters[k - 1], color: RED }]];
  if (prob) out.push([Footage, b(pb), b(hit), { ...MOVE, gray: true, tint: .4, live: `✕  ${TX.liveP} 0${k}`, liveColor: RED, ...live, ...prob(pb, hit) }]);
  out.push([Footage, b(hit), b(next), { ...MOVE, tint: .15, live: `✓  ${TX.liveF}`, liveColor: 'accent', ...live, ...fix(hit, next) }]);
  return out;
}
const sg = (s, o) => ({ at: b(s), ...o });
// a fast montage, one shot every 0.4 s or more: [sequence, from (s), zoom centre]
const montage = (t0, t1, L, gray) => { const n = Math.max(1, Math.min(L.length, Math.floor((t1 - t0) / .4))), d = (t1 - t0) / n;
  return L.slice(0, n).map(([name, from, f], i) => sg(t0 + i * d, { name, from, z: 1.5, f, gray, pan: 0, push: .3 })); };
const P7 = [['empty', 3, PITCH], ['club', 4, [.12, .45]], ['tl', 1, [.3, .45]], ['rrwork', 2, [.4, .5]], ['alpage', 2, TABLE], ['sq', 1, PITCH], ['alhub', .5, [.25, .6]]];
const F7 = [['fill', 2.9, REQ], ['spent', 1, SPENT], ['rrdone', .3, [.9, .04]], ['clubp', 1.5, [.12, .45]], ['bl', .8, NET], ['albuy', 2, RESELL], ['settings', 9.5, [.56, .45]]];

export default {
  title: TX.title,
  bpm: 120, beats: b(T.END), fps: 60,
  palette: { bg: '#0A0A0A', paper: '#FAFAFA', accent: '#E8C062', hot: '#F2D27E', ink: '#0A0A0A' },
  hud: TX.hud, hudOut: [b(T.LOGO) - 2, b(T.LOGO)],
  camDrift: [.06, 1.2, 24],
  logo: 'logo.svg',
  music: { file: 'audio/music.wav', offset: 0, stopBeat: b(T.LOGO), gain: -6 },
  vo: { dir: 'audio/vo', lines: VO_LINES, over: 11, duckMusic: 8, duckSfx: 7 },
  sounds: { slash: 4, hit: null, impact: 1 },   // hit muted in the whole series
  cues: [[b(T.DROP), 'riser', .9], [b(T.DROP), 'drop', 1], [b(T.OUT), 'drop', .8]],

  scenes: [
    // INTRO: five minutes on the Web App become an hour (a clock races), SBCs, prices, selling, one by one
    [Footage, 0, b(T.DROP - 1.3), { ...MOVE, gray: true, tint: .45, segs: [
      sg(0, { name: 'hub', from: .2, rate: .6, z: 1.15, f: [.5, .5], push: .35 }),
      sg(a('hour') - .15, { name: 'club', from: 2, rate: 3, z: 1.9, f: [.12, .45], pan: 380, push: .5 }),
      sg(a('sbcs'), { name: 'empty', from: 1.5, z: 1.15, f: PITCH }),
      sg(a('prices'), { name: 'clubp', from: .5, z: 1.9, f: [.12, .4], pan: 380, push: .35 }),
      sg(a('selling'), { name: 'tl', from: .5, z: 1.2, f: [.4, .5] })],
      words: [W_('five'), off('hour'), [ab('hour'), TX.hour, 'hot'], [b(WE.v02 + .2), null], W_('sbcs'), W_('prices'), W_('selling'), W_('onebyone', 'hot')],
      tc: s => { const t5 = a('five') - .2, th = a('hour'); if (s > th + 1.6) return '';
        const m = s < t5 ? 5 * s / t5 : Math.min(60, 5 + 55 * Math.min(1, (s - t5) / (th - t5)) ** 2), sec = Math.floor(m * 60);
        return `${TX.clock}   ${Math.floor(sec / 3600)}:${String(Math.floor(sec / 60) % 60).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`; },
      tcY: 990 }],
    [Words, b(T.DROP - 1.3), b(T.DROP), { shots: [
      { at: b(T.DROP - 1.3), style: 'slam', text: TX.stop, color: RED, fx: 'hit' },
      { at: b(T.DROP - .7), style: 'slam', text: TX.clicking, ground: 'paper', fx: 'hit' },
    ] }],

    // WHAT IT IS (the drop): a browser extension, inside the Web App
    [Hero, b(T.DROP), b(a('inside') - .1), { ...TX.hero1, land: .35, whipOut: [0, 1150, .13],
      bg: { name: 'counter', from: .5, rate: .2, tint: .3, z: 1.35, push: .6, pan: 500, origin: '50% 30%' } }],
    [Footage, b(a('inside') - .1), b(WE.v04 + .35), { push: .25, segs: [sg(a('inside') - .1, { name: 'counter', from: 1, z: 2.6, f: [.06, .02], pan: 0, hit: b(a('inside')) })],
      words: [[ab('inside'), TX.inside, 'accent']], ...low, tint: .2 }],
    [Footage, b(WE.v04 + .35), b(T.CH1), { tint: .3, segs: [...montage(WE.v04 + .35, a('f7'), P7, true), ...montage(a('f7'), T.CH1, F7, false)],
      words: [[ab('p7'), TX.p7, RED], [ab('f7'), TX.f7, 'accent']], size: 240 }],

    // 01 SBCs BY HAND -> Farut SBC: two seconds, seven out of seven
    ...chapter(1, (s, e) => ({ segs: [
      sg(s, { name: 'empty', from: 1.5, z: 1.12, f: PITCH, push: .3 }),
      sg(a('req7'), { name: 'empty', from: 3, z: 1.75, f: REQ }),
      sg(a('dig'), { name: 'club', from: 2, rate: 2.4, z: 1.9, f: [.12, .45], pan: 380, push: .3 }),
      sg(a('press'), { name: 'empty', from: 10.6, z: 1.7, f: BTN })],
      words: [W_('players8'), W_('req7'), off('dig'), W_('cardby', RED), off('press'), W_('button', 'accent')] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'fill', from: CLICK - .05, z: 1.7, f: BTN, hit: b(s + .05) }),
      sg(s + 1.2, { name: 'fill', from: CLICK - .05 + 1.2, z: 1.15, f: PITCH }),
      sg(s + 1.75, { name: 'fill', from: CLICK - .05 + 1.75, z: 1.8, f: BTN }),
      sg(s + 2.2, { name: 'fill', from: CLICK - .05 + 2.2, z: 1.15, f: PITCH }),
      sg(s + 2.9, { name: 'fill', from: CLICK - .05 + 2.9, z: 1.75, f: REQ }),
      sg(a('dup') - .1, { name: 'fill', from: 3.6, rate: .7, z: 1.5, f: PITCH })],
      words: [W_('two'), W_('seven', 'accent'), W_('dup'), W_('storage'), W_('locked', 'accent'), [b(WE.v10 + .3), null]], ...low,
      tc: s => s < 3.4 ? `${TX.timer}   ${Math.min(LAND - CLICK, Math.max(0, s - .05)).toFixed(1)} S` : '', tcY: 175 }),
    T.CH2),

    // 02 MISSING PLAYERS -> concepts bought in one go, under your max price
    ...chapter(2, (s, e) => ({ segs: [
      sg(s, { name: 'sq', from: .2, z: 1.12, f: PITCH }),
      sg(a('search6'), { name: 'sq', from: 3.0, rate: .4, z: 1.9, f: [.2, .45] }),
      sg(a('chances'), { name: 'sq', from: 3.3, rate: .4, z: 1.9, f: [.55, .3] })],
      words: [W_('c6'), W_('search6'), W_('chances', RED), W_('overpay', RED)] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'menu', from: .75, z: 1.12, f: [.45, .5], hit: b(s + .05) }),
      sg(a('allgo') - .1, { name: 'panel', from: 0, rate: .3, z: 2, f: EST }),
      sg(a('maxp') - .1, { name: 'panel', from: 1.2, rate: .3, z: 2.2, f: MAX }),
      sg(a('six') - .9, { name: 'pbuy', from: .45, z: 2, f: BUY, hit: b(a('six') - .5) }),
      sg(a('six') - .2, { name: 'lapse', from: 0, rate: 24, z: 1.3, f: [.45, .5] }),
      sg(a('coins') - .1, { name: 'spent', from: .5, rate: .3, z: 2.2, f: SPENT }),
      sg(WE.v13 + .6, { name: 'sent', from: .2, z: 1.4, f: SENT, hit: b(WE.v13 + .65) })],
      words: [W_('allgo'), W_('maxp', 'accent'), W_('six'), W_('coins', 'accent'), [b(WE.v13 + .4), null]], ...low,
      tc: (s, q) => q.rate > 2 ? '▶▶  ×24' : '', tcY: 990 }),
    T.CH3),

    // 03 POINTS SBCs -> Smart select: five cards, 1,260 points, the pack
    ...chapter(3, (s, e) => ({ segs: [
      sg(s, { name: 'rrhub', from: .9, z: 1.25, f: [.7, .7] }),
      sg(a('pts') - .1, { name: 'rrwork', from: 2.1, z: 1.1, f: [.4, .5] })],
      words: [W_('pts'), W_('wasting', RED), W_('good', RED)] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'rrsel', from: .07, rate: .75, z: 1.1, f: [.4, .5], hit: b(s + .05) }),
      sg(a('p1260') - .1, { name: 'rrsel', from: 1.61, rate: .75, z: 1.4, f: [.9, .04] }),
      sg(a('submit') - .1, { name: 'rrrev', from: 1, z: 1.6, f: [.22, .3] }),
      sg(a('pack') - .3, { name: 'rrdone', from: 0, rate: 0, z: 1.15, f: [.5, .5], hit: b(a('pack') - .25) }),
      sg(a('pack') + .5, { name: 'rrdone', from: .3, z: 1.35, f: [.9, .04], push: .3 })],
      words: [W_('smart', 'accent'), W_('p1260'), W_('submit'), W_('pack', 'accent'), [b(WE.v16 + .5), null]], ...low }),
    T.CH4),

    // 04 CARD VALUE -> a price on every card, the club sorted by value (the grid only: never the details panel)
    ...chapter(4, (s, e) => ({ segs: [
      sg(s, { name: 'club', from: 2, rate: 1.5, z: 1.9, f: [.12, .45], pan: 380, push: .3 }),
      sg(a('oneplayer') - .1, { name: 'club', from: 4, rate: .3, z: 2.2, f: [.14, .3], pan: 300, push: .4 })],
      words: [W_('another'), W_('oneplayer', RED), W_('time', RED)] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'clubp', from: .3, z: 2.4, f: [.14, .25], pan: 300, push: .35, hit: b(s + .05) }),
      sg(a('every') - .1, { name: 'clubp', from: 1.5, z: 1.9, f: [.12, .45], pan: 380, push: .35 }),
      sg(a('sorts') - .1, { name: 'sorted', from: .3, rate: .6, z: 2.0, f: [.14, .3], pan: 300, push: .35, hit: b(a('sorts')) })],
      words: [W_('market', 'accent'), W_('every'), W_('sorts', 'accent'), [b(WE.v19 + .5), null]], ...low }),
    T.CH5),

    // 05 SELLING -> Bulk list: market value, profit after tax before listing
    ...chapter(5, (s, e) => ({ segs: [
      sg(s, { name: 'tl', from: 1.0, z: 1.2, f: [.3, .45] }),
      sg(a('guessing') - .1, { name: 'tl', from: 2.4, z: 1.6, f: [.2, .5] })],
      words: [W_('cardby5'), W_('guessing', RED)] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'bl', from: .1, rate: .5, z: 1.25, f: [.4, .45], hit: b(s + .05) }),
      sg(a('mvalue') - .1, { name: 'bl', from: .65, rate: .1, z: 1.9, f: MARKET }),
      sg(a('profit') - .1, { name: 'bl', from: .8, rate: .1, z: 2.1, f: NET }),
      sg(WE.v22 + .3, { name: 'bl', from: .95, rate: .05, z: 1.3, f: [.45, .5] })],
      words: [W_('bulk', 'accent'), W_('mvalue'), W_('profit'), [ab('before'), TX.net, 'accent'], [b(WE.v22 + .9), null]], ...low }),
    T.CH6),

    // 06 THE ALBUM -> the cheapest plan to the next grade, bought and put back on sale
    ...chapter(6, (s, e) => ({ segs: [
      sg(s, { name: 'alhub', from: .2, z: 1.2, f: [.25, .6] }),
      sg(a('which') - .1, { name: 'alpage', from: 2, z: 1.25, f: TABLE }),
      sg(a('grade') - .1, { name: 'alpage', from: 5, z: 1.9, f: [.6, .42] })],
      words: [W_('sets'), W_('which', RED), W_('grade', RED)] }),
    (s, e) => ({ segs: [
      sg(s, { name: 'alpage', from: 1, z: 1.7, f: GRADES, hit: b(s + .05) }),
      sg(a('cheapest') + .4, { name: 'alpage', from: 4, z: 1.8, f: PLAN }),
      sg(a('twoc') - .1, { name: 'alpanel', from: .5, rate: .5, z: 1.3, f: [.45, .45] }),
      sg(a('c400') - .1, { name: 'alpanel', from: 1.5, rate: .5, z: 1.8, f: [.5, .55] }),
      sg(a('back') - .1, { name: 'albuy', from: .1, z: 2, f: RESELL, hit: b(a('back')) })],
      words: [W_('cheapest', 'accent'), W_('twoc'), W_('c400', 'accent'), W_('back'), [b(WE.v25 + .5), null]], ...low }),
    T.CH7),

    // 07 YOUR ACCOUNT -> never your EA password, one switch per tool, the submit counter
    ...chapter(7, null, (s, e) => ({ segs: [
      sg(s, { name: 'settings', from: 4.5, rate: .5, z: 1.3, f: [.45, .5], hit: b(s + .05) }),
      ...montage(a('switch') - .1, a('counter') - .1, [['settings', 7.7, [.56, .4]], ['settings', 4.8, [.6, .55]], ['settings', 8.3, [.5, .7]], ['settings', 6.2, [.62, .35]], ['settings', 4.7, [.4, .3]]], false).map(q => ({ ...q, z: 2.2, push: .6 })),
      sg(a('counter') - .1, { name: 'pill', from: 0, rate: 0, z: 1.25, f: [.5, .4], pan: 160, push: .22, hit: b(a('counter')) })],
      words: [W_('never', 'accent'), W_('ever'), W_('switch', 'accent'), W_('pertool'), W_('counter', 'accent'), [b(WE.v27 + .4), null]], y: 800, size: 170 }),
    T.MORE),

    // AND MORE: quick cuts, one tool per word
    [Footage, b(T.MORE), b(T.OUT), { ...MOVE, tint: .3, segs: [
      sg(T.MORE, { name: 'lapse', from: 0, rate: 24, z: 1.3, f: [.45, .5] }),
      sg(a('mbulk') - .05, { name: 'hub', from: 1, z: 1.3, f: [.5, .5] }),
      sg(a('filters') - .05, { name: 'sorted', from: 2, z: 1.9, f: [.12, .4], pan: 380, push: .4 }),
      sg(a('packs') - .05, { name: 'sent', from: .2, z: 1.3, f: [.6, .4] }),
      sg(a('langs') - .05, { name: 'club', from: 2, rate: 3, z: 1.9, f: [.12, .45], pan: 380, push: .5 })],
      words: [W_('mbulk'), W_('filters'), W_('packs'), W_('langs', 'accent'), [b(WE.v28 + .4), null]], size: 190 }],

    // THE NAME, THE OFFER, WHERE
    [Hero, b(T.OUT), b(a('free') - .15), { ...TX.hero2, land: (a('t81') - T.OUT) / ((a('free') - .15 - T.OUT) / 8), whipOut: [0, 1150, .13],
      bg: { name: 'club', from: 3, rate: 1.2, tint: .3, z: 1.9, push: .6, pan: 380, origin: '12% 45%' } }],
    [Words, b(a('free') - .15), b(T.LOGO) - 1, { shots: [
      { at: ab('free'), style: 'slam', text: TX.free, ground: 'accent', fx: 'hit' },
      { at: ab('noacc'), style: 'cut', text: TX.noacc, color: 'paper', size: 260, rot: 2, rgb: true, fx: 'beat' },
      { at: ab('everyt'), style: 'cut', text: TX.everyt, color: 'paper', size: 260, rot: -2, rgb: true, fx: 'beat' },
      { at: ab('h72'), style: 'slam', text: TX.h72, ground: 'paper', fx: 'punch' },
      { at: ab('h72b'), style: 'slam', text: TX.h72b, ground: 'accent', fx: 'hit' },
      { at: ab('nocard'), style: 'cut', text: TX.nocard, color: 'accent', size: 300, rot: 3, rgb: true, fx: 'beat' },
      ...(TX.extra || []).map(([n, text, color, ground]) => ({ at: ab(n), style: 'cut', text, color, ground, size: 280, rot: 2, rgb: true, fx: 'beat' })),
      { at: ab('chrome'), style: 'cut', text: TX.chrome, color: 'paper', size: 300, rot: -2, rgb: true, fx: 'beat' },
      { at: ab('firefox'), style: 'cut', text: TX.firefox, color: 'accent', size: 300, rot: 2, rgb: true, fx: 'beat' },
      { at: ab('android'), style: 'cut', text: TX.android, color: 'paper', size: 300, rot: -2, rgb: true, fx: 'beat' },
      { at: ab('url'), style: 'cut', text: TX.url, color: 'ink', ground: 'accent', size: 220, rot: -2, rgb: true, fx: 'beat', flip: { at: 1, ground: 'paper' } },
    ].sort((p, q) => p.at - q.at), exit: { type: 'flash', at: b(T.LOGO) - 1.7 } }],
    [Logo, b(T.LOGO) - 1, b(T.END), { mark: ['symbole-f-signature'], word: ['lettre-f-0', 'lettre-a-1', 'lettre-r-2', 'lettre-u-3', 'lettre-t-4'],
      tagline: TX.tagline, small: TX.small, width: 720 }],
  ],

  captions: chunk(VO_CAPTIONS, 60),
};
