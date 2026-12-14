// spec.js (français) : le même film que ../film1-dce/spec.js (mêmes images, même musique, même chute sur le clic),
// avec la voix française (Gemini Charon et Orus en alternance, tools/vo_fr.py) et les mots à l'écran en français,
// recalés sur les mots dits (vo.js). Ligne 2 accélérée (tempo 1,18) pour que « bouton » tombe sur la chute.
import { Words, Hero, Logo, Footage } from './blocks.js';
import { VO_LINES, VO_CAPTIONS } from './vo.js';

const REQ = [.8, .32], BTN = [.8, .66], PITCH = [.38, .45];
const CLICK = .4, LAND = 2.7;
const low = { y: 900, size: 170 };   // les mots sous le produit, pour que l'écran reste lisible
const MOVE = { push: .12, pan: 300 };   // pan in stage px per s
const N = ' ';                    // espace insécable avant « ? »

export default {
  title: 'Farut - pour les joueurs de DCE',
  bpm: 120, beats: 81, fps: 60,
  palette: { bg: '#0A0A0A', paper: '#FAFAFA', accent: '#E8C062', hot: '#F2D27E', ink: '#0A0A0A' },
  hud: 'FARUT  ·  SOLVEUR DE DCE', hudOut: [78, 80],
  camDrift: [.06, 1.2, 24],
  logo: 'logo.svg',
  music: { file: 'audio/music.mp3', offset: 58.458, farutSignatureHz: 349.23, gain: -5.5 },
  vo: { dir: 'audio/vo', lines: VO_LINES, over: 11, duckMusic: 8, duckSfx: 7 },
  sounds: { slash: 4, hit: null, impact: 1 },
  cues: [[20, 'riser', .9], [20, 'drop', 1]],

  scenes: [
    // LE PROBLÈME
    [Footage, 0, 6.04, { ...MOVE, segs: [{ at: 0, name: 'empty', from: 1.5, fx: .38, z: 1.12, f: PITCH, push: .3 },
      { at: 3.2, name: 'empty', from: 3, fx: .8, z: 1.75, f: REQ }],
      words: [[.6, '8 JOUEURS.'], [3.2, '7 CONDITIONS.', 'accent']], tint: .45 }],
    [Footage, 6.04, 8.15, { ...MOVE, segs: [{ at: 6.04, name: 'hub', from: .4, fx: .3, z: 1.12, f: [.3, .3] }],
      words: [[6.04, 'UNE DCE.']], tint: .45 }],
    [Footage, 8.15, 15.41, { ...MOVE, segs: [{ at: 8.15, name: 'empty', from: 6, fx: .8, z: 1.9, f: REQ },
      { at: 10.15, name: 'empty', from: 7, fx: .8, z: 2.1, f: [.8, .26] },
      { at: 11.85, name: 'empty', from: 8, fx: .8, z: 2.1, f: [.8, .36] },
      { at: 13.85, name: 'empty', from: 9, fx: .38, z: 1.15, f: PITCH, push: .3 }],
      words: [[8.15, 'MÊME CHAMPIONNAT.'], [10.15, 'MÊME CLUB.'], [11.85, 'COLLECTIFS.'], [13.85, 'NOTE.']], tint: .5 }],
    [Footage, 15.41, 17.9, { ...MOVE, segs: [{ at: 15.41, name: 'club', from: .2, rate: 1.4, fx: .45, z: 1.1 }],
      words: [[15.41, 'CARTE PAR CARTE.', 'accent']], tint: .45 }],
    [Words, 17.9, 20, { shots: [
      { at: 18, style: 'cut', text: 'OU', color: 'accent', size: 600, rot: -3, rgb: true, fx: 'beat' },
      { at: 19.3, style: 'slam', text: 'UN BOUTON.', ground: 'accent', fx: 'hit' },
    ] }],

    // LA SOLUTION (la chute)
    [Footage, 20, 28, { ...MOVE, segs: [{ at: 20, name: 'fill', from: CLICK - .05, fx: .8, z: 1.7, f: BTN, hit: 20.05 },
      { at: 22.4, name: 'fill', from: CLICK - .05 + 1.2, fx: .45, z: 1.15, f: PITCH },
      { at: 23.5, name: 'fill', from: CLICK - .05 + 1.75, fx: .8, z: 1.8, f: BTN },
      { at: 24.4, name: 'fill', from: CLICK - .05 + 2.2, fx: .45, z: 1.15, f: PITCH },
      { at: 25.8, name: 'fill', from: CLICK - .05 + 2.9, fx: .8, z: 1.75, f: REQ }],
      words: [[22.7, '2 SECONDES.'], [24.5, null]], tint: .15,
      tc: a => `FARUT SBC   ${Math.min(LAND - CLICK, Math.max(0, a - .05)).toFixed(1).replace('.', ',')} S`, tcY: 990 }],
    [Footage, 28, 34, { ...MOVE, segs: [{ at: 28, name: 'fill', from: 3.6, rate: .8, fx: .38, z: 1.5, f: PITCH }],
      words: [[28.58, 'DOUBLONS'], [30.06, 'STOCKAGE'], [31.5, 'EN PREMIER.', 'accent'], [33, null]], tint: .2, ...low }],

    // DCE À POINTS
    [Footage, 34, 46, { ...MOVE, segs: [{ at: 34, name: 'rrhub', from: .9, fx: .7, z: 1.25, f: [.7, .7] },
      { at: 36, name: 'rrwork', from: 2.1, fx: .4, z: 1.1, f: [.4, .5] },
      { at: 37.9, name: 'rrsel', from: .07, rate: .75, fx: .4, z: 1.1, f: [.4, .5], hit: 37.95 },
      { at: 42.1, name: 'rrsel', from: 1.645, rate: .75, fx: .9, z: 1.4, f: [.9, .04] }],
      words: [[34.7, `DCE À POINTS${N}?`], [36, null], [37.9, 'SMART SELECT.', 'accent'], [39.2, null]], tint: .2 }],
    [Footage, 46, 52.5, { ...MOVE, segs: [{ at: 46, name: 'rrrev', from: 1, fx: .3, z: 1.6, f: [.22, .3] },
      { at: 48.54, name: 'rrdone', from: 0, rate: 0, fx: .5, z: 1.15, f: [.5, .5], hit: 48.57 },
      { at: 50.46, name: 'rrdone', from: .3, rate: 1, fx: .7, z: 1.35, f: [.9, .04], push: .3 }],
      words: [[48.54, 'VALIDÉE.'], [50.46, 'LE PACK EST À TOI.', 'accent'], [52.2, null]], tint: .2, ...low }],

    // LE NOM, L'OFFRE
    [Hero, 52.5, 62, { kicker: 'FARUT. LE SOLVEUR', title: 'DE DCE.', land: 4.04, sub: 'pour la Web App FC 27', whipOut: [0, 1150, .13],
      bg: { name: 'club', from: .2, rate: 1.2, tint: .45, z: 1.2, push: .45, pan: 300, origin: '40% 45%' } }],
    [Words, 62, 71, { shots: [
      { at: 62.3, style: 'slam', text: 'GRATUIT', ground: 'accent', fx: 'hit' },
      { at: 63.26, style: 'slam', text: 'À INSTALLER.', ground: 'paper', dot: true, fx: 'punch', flip: { at: 1, ground: 'accent', color: 'ink' } },
      { at: 64.98, style: 'cut', text: 'SUR', color: 'accent', size: 360, rot: 3, rgb: true, fx: 'beat' },
      { at: 65.42, style: 'cut', text: 'CHROME', color: 'paper', size: 300, rot: -2, rgb: true, fx: 'beat' },
      { at: 66.3, style: 'cut', text: 'ET', color: 'accent', size: 360, rot: -3, rgb: true, fx: 'beat' },
      { at: 67.02, style: 'cut', text: 'ANDROID', color: 'accent', size: 300, rot: 2, rgb: true, fx: 'beat', flip: { at: 1, ground: 'paper' } },
      { at: 68.7, style: 'cut', text: 'FARUT.APP', color: 'ink', ground: 'accent', size: 220, rot: -2, rgb: true, fx: 'beat', flip: { at: 0.9, ground: 'paper' } },
    ], exit: { type: 'flash', at: 70.3 } }],
    [Logo, 71, 81, { mark: ['symbole-f-signature'], word: ['lettre-f-0', 'lettre-a-1', 'lettre-r-2', 'lettre-u-3', 'lettre-t-4'],
      tagline: 'Le solveur de DCE pour la Web App FC 27.', small: 'FARUT.APP  ·  CHROME · ANDROID', width: 720 }],
  ],

  captions: VO_CAPTIONS,
};
