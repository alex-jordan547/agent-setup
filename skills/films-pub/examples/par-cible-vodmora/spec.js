// spec.js: Vodmora, film 2 of the series "one film per audience": Pro Clubs coaches.
// The problem (the build): eleven goals conceded, four hours of VOD to rewatch to show the team why. The drop (film beat 16,
// music 68.46 s) lands on "paste": every goal scored and conceded, match by match, each clip from 15 s before the goal,
// so the coach can show why it went in. The user's own reasons for goals 11, 12 and 18 (2026-11-01); goal 16 is what the
// frames show (a foul in the box, the penalty saved, the rebound in with nobody on it). Then one reel for the team, the
// measured proof (SPEED: a 1 h 59 Club Pro VOD ready in 33 s), the sign-up.
// Pictures: the user's own stream (a prod job of 2026-10-31), the conceded goals the
// user picked on a numbered reel (11, 12, 16, 18); the reel editor captured in prod on 2026-11-01 (account in English).
// Voice: Kokoro am_michael (tools/vo.py); captions are the spoken words on the beats they are said (vo.js).
// Music: "Sport" by Sub_Clair (Pixabay, not registered in Content ID), 120 BPM.
import { Words, Hero, Progress, Picture, Logo, Footage, Buried, Breakdown } from './blocks.js';
import { VO_LINES, VO_CAPTIONS } from './vo.js';

const GOALS = [['GOAL 7', 'bg', 'paper'], ['GOAL 11', 'accent', 'ink'], ['GOAL 12', 'paper', 'ink'], ['GOAL 15', 'bg', 'accent'],
  ['GOAL 16', 'accent', 'ink'], ['GOAL 18', 'bg', 'paper'], ['GOAL 19', 'paper', 'ink'], ['GOAL 22', 'bg', 'accent']];
const MOVE = { pan: 240, push: .42, tilt: 6, drift: .55 };
// a freeze: the frame the reason is about, held while it slams in
const hms = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, '0')}:${String(Math.floor(s) % 60).padStart(2, '0')}`;
const hold = (at, name, from, fx) => ({ at, name, from, rate: 0, fx });

export default {
  title: 'Vodmora - for Pro Clubs coaches',
  bpm: 120, beats: 106, fps: 60,
  palette: { bg: '#0A0A0A', paper: '#FAFAFA', accent: '#D61A57', hot: '#FF2E6E', ink: '#0A0A0A' },
  hud: 'VODMORA  ·  FOR PRO CLUBS COACHES', hudOut: [103, 105],
  camDrift: [.06, 1.2, 24],
  logo: 'logo.svg',
  // beat 0 = 60.458 s of the track (a downbeat), so its drop (68.46 s) lands on film beat 16; hard stop on the logo
  music: { file: 'audio/music.mp3', offset: 60.458, stopBeat: 96, gain: -5.5 },
  vo: { dir: 'audio/vo', lines: VO_LINES, over: 11, duckMusic: 8, duckSfx: 7 },
  sounds: { slash: 4, hit: null, impact: 1 },   // hit muted in the whole series (the user found it grating, 2026-11-01)
  cues: [[16, 'riser', .9], [16, 'drop', 1]],

  scenes: [
    // THE PROBLEM: a goal going in, then lost in four hours of VOD
    [Footage, 0, 6.5, { segs: [{ at: 0, name: 'c11', from: 14.3, fx: .3, f: [.3, .45], z: 1.1, hit: 2.8 },
      { at: 3.6, name: 'c11', from: 19.25, rate: .7, fx: .45, f: [.45, .4], z: 1.05 }],
      words: [[.66, '11 MATCHES.'], [3.32, '11 CONCEDED.', 'accent']], tint: .2 }],
    [Buried, 6.5, 12.2, { name: 'c11', sec: 15.75, fromS: 5205, endS: 14860, end: '4:07:40', tcAt: 9.2, roll: 1.6 }],
    [Footage, 12.2, 15, { segs: [{ at: 12.2, name: 'c11', from: 0, rate: 6, fx: .5, z: 1.06, push: .02 }], words: [[12.3, 'REWATCHING.']], tint: .45,
      tc: (a, s) => `◀◀  ▶▶   ${hms(5205 + s.from + a * s.rate)}`, tcY: 860 }],
    [Words, 15, 16, { shots: [{ at: 15.2, style: 'cut', text: 'OR', color: 'accent', size: 600, rot: -3, rgb: true, fx: 'beat' }] }],

    // THE SOLUTION (the drop)
    [Words, 16, 19, { shots: [
      { at: 16, style: 'punch3d', text: 'PASTE', ground: 'accent', fx: 'punch', big: true },
      { at: 16.85, style: 'slam', text: 'THE LINK.', ground: 'paper', in: 'whipY' },
    ] }],
    [Picture, 19, 26.5, { ...MOVE, quiet: true, src: 'art/results.png', reveal: 'zoom', words: [[2.1, 'SCORED.'], [3.2, 'CONCEDED.', 'accent'], [5.2, 'MATCH BY MATCH.']],
      focus: [.45, .35], tint: .4, cutIns: [[2.1, 1.7, [.86, .29]], [3.2, 1.5, [.5, .36]], [5.2, 1.6, [.84, .74]]] }],

    // WHY IT WENT IN: each goal from its build-up, the reasons frozen on the moments
    [Breakdown, 26.5, 41.5, { goal: 15.7, hit: 41.2, tag: 'CONCEDED  1/4  ·  52’', tagAt: 33.5,
      segs: [{ at: 26.5, name: 'c11', from: 15.7, rate: -31, fx: .3 }, { at: 27.5, name: 'c11', from: 0.2, rate: 2.84, fx: .5 },
        { at: 33, name: 'c11', from: 8.0, rate: .706, fx: .5 }, hold(36.4, 'c11', 9.2, .5), { at: 37.6, name: 'c11', from: 9.2, rate: 3.61, fx: [.45, .2] }],
      words: [[29.2, '15 SECONDS'], [31, 'BEFORE.', 'accent'], [32.6, null]], calls: [[36.4, 'LOST IN MIDFIELD.']] }],
    [Breakdown, 41.5, 52.6, { goal: 14.85, hit: 51.6, tag: 'CONCEDED  2/4  ·  72’', tagAt: 41.7,
      segs: [{ at: 41.5, name: 'c12', from: .2, rate: 1.14, fx: [.3, .2] }, hold(44.4, 'c12', 1.85, .2), { at: 44.9, name: 'c12', from: 1.85, rate: 3.35, fx: .4 },
        hold(46.6, 'c12', 4.7, .4), { at: 47, name: 'c12', from: 4.7, rate: 3.43, fx: .35 }, hold(48.4, 'c12', 7.1, .3),
        { at: 48.8, name: 'c12', from: 7.1, rate: 1.08, fx: .25 }, hold(50.1, 'c12', 7.8, .2), { at: 50.4, name: 'c12', from: 7.8, rate: 1.08, fx: .15 },
        { at: 51.6, name: 'c12', from: 8.45, rate: .5, fx: .15 }],
      calls: [[44.4, 'CLEARANCE.'], [46.6, 'DUEL LOST.'], [48.4, 'EMPTY MIDDLE.'], [50.1, 'THE GAP.']] }],
    [Breakdown, 52.6, 60.8, { goal: 14.85, hit: 59.6, tag: 'CONCEDED  3/4  ·  47’', tagAt: 52.7,
      segs: [{ at: 52.6, name: 'c16a', from: 0, rate: .9, fx: .55 }, hold(55, 'c16a', 1.08, .55), { at: 55.6, name: 'c16b', from: .3, rate: 1.22, fx: .5 },
        { at: 57.4, name: 'c16b', from: 1.7, rate: 2.33, fx: .75 }, hold(58, 'c16b', 2.4, .75), { at: 58.5, name: 'c16b', from: 2.4, rate: .9, fx: [.75, .82] },
        { at: 59.6, name: 'c16b', from: 2.95, rate: .7, fx: .82 }],
      calls: [[55, 'FOUL IN THE BOX.'], [58, 'NOBODY ON THE REBOUND.']] }],
    [Breakdown, 60.8, 67.2, { goal: 14.9, hit: 65.8, tag: 'CONCEDED  4/4  ·  11’', tagAt: 60.9,
      segs: [{ at: 60.8, name: 'c18a', from: 0, rate: 1, fx: .55 }, hold(62.8, 'c18a', 1, .6), { at: 63.2, name: 'c18a', from: 1, rate: 1, fx: [.62, .86] },
        { at: 66, name: 'c18b', from: .2, rate: .8, fx: .5 }],
      calls: [[62.8, 'POOR DEFENDING.']] }],

    // ONE REEL FOR THE TEAM
    [Picture, 67.2, 75, { ...MOVE, quiet: true, src: 'art/reel.png', reveal: 'zoom', words: [[1.8, 'ONE REEL.'], [4.5, 'FOR YOUR TEAM.', 'accent']], focus: [.5, .5], tint: .45,
      cutIns: [[2.6, 1.6, [.62, .9]], [3.6, 1.7, [.86, .2]], [5.6, 1.5, [.5, .45]]] }],

    // THE PROOF
    [Progress, 75, 82.5, { lines: ['2-HOUR SESSION.', '33 SECONDS.'], second: 5.1, run: [.8, 4.9], wipe: .9, label: 'FINDING THE GOALS', doneLabel: '✓  READY FOR THE TEAM', doneRight: '33 S',
      counter: p => `${String(Math.round(p * 33)).padStart(2, '0')} S`, cards: GOALS, push: .14, roll: 2.2, camEase: 'out', whipIn: [0, 1150, .13], whipOut: [1700, 0, .13, -2] }],
    [Hero, 82.5, 89.4, { kicker: 'VODMORA. MADE FOR PRO CLUBS', title: 'COACHES.', land: 2.85, sub: 'every goal, the whole build-up', whipOut: [0, 1150, .13],
      bg: { name: 'c12', from: 3.2, rate: .5, tint: .62, z: 1.2, origin: '50% 45%' } }],
    [Words, 89.4, 96, { shots: [
      { at: 89.4, style: 'slam', text: 'FREE', ground: 'accent', fx: 'hit' },
      { at: 90.1, style: 'slam', text: 'TO START.', ground: 'paper', dot: true, fx: 'punch', flip: { at: 1.2, ground: 'accent', color: 'ink' } },
      { at: 91.6, style: 'cut', text: 'VODMORA.COM', color: 'accent', size: 165, rot: -2, rgb: true, fx: 'beat', flip: { at: .9, ground: 'paper' } },
      { at: 93.4, style: 'pair', text: ['3 ANALYSES', 'A MONTH.'], fx: 'beat' },
    ], exit: { type: 'flash', at: 95.3 } }],

    // THE NAME
    [Logo, 96, 106, { mark: ['cercle-ouvert', 'moment-detache'], word: ['lettre-V-0', 'lettre-o-1', 'lettre-d-2', 'lettre-m-3', 'lettre-o-4', 'lettre-r-5', 'lettre-a-6'],
      tagline: 'Every goal, as a clip.', small: 'VODMORA.COM  ·  FREE TO START', width: 840 }],
  ],

  captions: VO_CAPTIONS,
};
