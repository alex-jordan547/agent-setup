// spec.js: Farut, film 1 of the series "one film per audience": SBC players on the FC 27 Web App.
// The problem: Pumpkin Seeds, eight players and seven requirements, built by hand card by card from the club.
// The drop (film beat 20, music 68.46 s) lands on the click on "Farut SBC": the squad fills in 2.3 s, 7/7 in green.
// Then a points SBC (Gold Re-Roll) done with Smart select: five cards for 1,260 points (the take's own toast), reviewed, submitted, the pack.
// Pictures: the user's own Web App (Dia, 2026-11-02, Farut 27.2.7), club name and username blurred while recording;
// rushes in ~/farut/films/rushes-2026-11-02 (dce1-brut, club2, reroll2), sequences cut by tools/footage.py (footage.json).
// Voice: Kokoro am_michael (tools/vo.py); captions are the spoken words on the beats they are said (vo.js).
// Music: "Sport" by Sub_Clair, 120 BPM.
import { Words, Hero, Logo, Footage } from './blocks.js';
import { VO_LINES, VO_CAPTIONS } from './vo.js';

// focus points in the 16:9 crop of the Web App (0-1): the requirements list, the Farut SBC button, the pitch
const REQ = [.8, .32], BTN = [.8, .66], PITCH = [.38, .45];
// the fill rush: the click registers .4 s in, the cards land 2.7 s in (2.3 s later)
const CLICK = .4, LAND = 2.7;
const low = { y: 900, size: 170 };   // words under the product, so the screen stays readable
// every UI shot keeps moving: a push (zoom per s) and a pan across each seg, alternating direction (finish.py dynamism)
const MOVE = { push: .12, pan: 300 };   // pan in stage px per s

export default {
  title: 'Farut - for SBC players',
  bpm: 120, beats: 81, fps: 60,
  palette: { bg: '#0A0A0A', paper: '#FAFAFA', accent: '#E8C062', hot: '#F2D27E', ink: '#0A0A0A' },
  hud: 'FARUT  ·  SBC SOLVER', hudOut: [78, 80],
  camDrift: [.06, 1.2, 24],
  logo: 'logo.svg',
  // beat 0 = 58.458 s of the track, so its drop (68.458 s) lands on film beat 20; hard stop on the logo
  music: { file: 'audio/music.mp3', offset: 58.458, stopBeat: 71, gain: -5.5 },
  vo: { dir: 'audio/vo', lines: VO_LINES, over: 11, duckMusic: 8, duckSfx: 7 },
  sounds: { slash: 4, hit: null, impact: 1 },   // hit muted in the whole series
  cues: [[20, 'riser', .9], [20, 'drop', 1]],

  scenes: [
    // THE PROBLEM: an empty SBC, its requirements, then the club to dig through
    [Footage, 0, 5.57, { ...MOVE, segs: [{ at: 0, name: 'empty', from: 1.5, fx: .38, z: 1.12, f: PITCH, push: .3 },
      { at: 2.84, name: 'empty', from: 3, fx: .8, z: 1.75, f: REQ }],
      words: [[.73, '8 PLAYERS.'], [2.84, '7 REQUIREMENTS.', 'accent']], tint: .45 }],
    [Footage, 5.57, 8.8, { ...MOVE, segs: [{ at: 5.57, name: 'hub', from: .4, fx: .3, z: 1.12, f: [.3, .3] }],
      words: [[5.57, 'ONE SBC.']], tint: .45 }],
    [Footage, 8.8, 14.3, { ...MOVE, segs: [{ at: 8.8, name: 'empty', from: 6, fx: .8, z: 1.9, f: REQ },
      { at: 10.27, name: 'empty', from: 7, fx: .8, z: 2.1, f: [.8, .26] },
      { at: 11.62, name: 'empty', from: 8, fx: .8, z: 2.1, f: [.8, .36] },
      { at: 12.72, name: 'empty', from: 9, fx: .38, z: 1.15, f: PITCH, push: .3 }],
      words: [[9.07, 'SAME LEAGUE.'], [10.27, 'SAME CLUB.'], [11.62, 'CHEMISTRY.'], [12.72, 'RATING.']], tint: .5 }],
    [Footage, 14.3, 17.4, { ...MOVE, segs: [{ at: 14.3, name: 'club', from: .2, rate: 1.4, fx: .45, z: 1.1 }],
      words: [[14.32, 'CARD BY CARD.', 'accent']], tint: .45 }],
    [Words, 17.4, 20, { shots: [
      { at: 17.75, style: 'cut', text: 'OR', color: 'accent', size: 600, rot: -3, rgb: true, fx: 'beat' },
      { at: 18.95, style: 'slam', text: 'ONE BUTTON.', ground: 'accent', fx: 'hit' },
    ] }],

    // THE SOLUTION (the drop): the click, the wait timed on screen, the squad in, every requirement green
    [Footage, 20, 28, { ...MOVE, segs: [{ at: 20, name: 'fill', from: CLICK - .05, fx: .8, z: 1.7, f: BTN, hit: 20.05 },
      { at: 22.4, name: 'fill', from: CLICK - .05 + 1.2, fx: .45, z: 1.15, f: PITCH },
      { at: 23.5, name: 'fill', from: CLICK - .05 + 1.75, fx: .8, z: 1.8, f: BTN },
      { at: 24.4, name: 'fill', from: CLICK - .05 + 2.2, fx: .45, z: 1.15, f: PITCH },
      { at: 25.8, name: 'fill', from: CLICK - .05 + 2.9, fx: .8, z: 1.75, f: REQ }],
      words: [[22.52, '2 SECONDS.'], [24.5, null]], tint: .15,
      tc: a => `FARUT SBC   ${Math.min(LAND - CLICK, Math.max(0, a - .05)).toFixed(1)} S`, tcY: 990 }],
    [Footage, 28, 34, { ...MOVE, segs: [{ at: 28, name: 'fill', from: 3.6, rate: .8, fx: .38, z: 1.5, f: PITCH }],
      words: [[28.67, 'DUPLICATES'], [30.3, 'STORAGE'], [31.47, 'FIRST.', 'accent'], [33, null]], tint: .2, ...low }],

    // POINTS SBC: Gold Re-Roll, Smart select, review, submit, the pack
    [Footage, 34, 46, { ...MOVE, segs: [{ at: 34, name: 'rrhub', from: .9, fx: .7, z: 1.25, f: [.7, .7] },
      { at: 36, name: 'rrwork', from: 2.1, fx: .4, z: 1.1, f: [.4, .5] },
      { at: 38.5, name: 'rrsel', from: .07, rate: .75, fx: .4, z: 1.1, f: [.4, .5], hit: 38.55 },
      { at: 42.6, name: 'rrsel', from: 1.61, rate: .75, fx: .9, z: 1.4, f: [.9, .04] }],
      words: [[34.92, 'POINTS SBC?'], [36, null], [38.52, 'SMART SELECT.', 'accent'], [39.7, null]], tint: .2 }],
    [Footage, 46, 52.5, { ...MOVE, segs: [{ at: 46, name: 'rrrev', from: 1, fx: .3, z: 1.6, f: [.22, .3] },
      { at: 47.82, name: 'rrdone', from: 0, rate: 0, fx: .5, z: 1.15, f: [.5, .5], hit: 47.85 },
      { at: 49.37, name: 'rrdone', from: .3, rate: 1, fx: .7, z: 1.35, f: [.9, .04], push: .3 }],
      words: [[47.82, 'SUBMIT.'], [49.37, 'PACK IS YOURS.', 'accent'], [51.6, null]], tint: .2, ...low }],

    // THE NAME, THE OFFER
    [Hero, 52.5, 62, { kicker: 'FARUT. THE SBC', title: 'SOLVER.', land: 3.97, sub: 'for the FC 27 Web App', whipOut: [0, 1150, .13],
      bg: { name: 'club', from: .2, rate: 1.2, tint: .45, z: 1.2, push: .45, pan: 300, origin: '40% 45%' } }],
    [Words, 62, 71, { shots: [
      { at: 62.66, style: 'slam', text: 'FREE', ground: 'accent', fx: 'hit' },
      { at: 63.11, style: 'slam', text: 'TO INSTALL.', ground: 'paper', dot: true, fx: 'punch', flip: { at: 1, ground: 'accent', color: 'ink' } },
      { at: 64.86, style: 'cut', text: 'ON', color: 'accent', size: 360, rot: 3, rgb: true, fx: 'beat' },
      { at: 65.31, style: 'cut', text: 'CHROME', color: 'paper', size: 300, rot: -2, rgb: true, fx: 'beat' },
      { at: 66.46, style: 'cut', text: 'ANDROID', color: 'accent', size: 300, rot: 2, rgb: true, fx: 'beat', flip: { at: 1, ground: 'paper' } },
      { at: 68.2, style: 'cut', text: 'FARUT.APP', color: 'ink', ground: 'accent', size: 220, rot: -2, rgb: true, fx: 'beat', flip: { at: 1, ground: 'paper' } },
    ], exit: { type: 'flash', at: 70.3 } }],
    [Logo, 71, 81, { mark: ['symbole-f-signature'], word: ['lettre-f-0', 'lettre-a-1', 'lettre-r-2', 'lettre-u-3', 'lettre-t-4'],
      tagline: 'The SBC solver for the FC 27 Web App.', small: 'FARUT.APP  ·  CHROME · ANDROID', width: 720 }],
  ],

  captions: VO_CAPTIONS,
};
