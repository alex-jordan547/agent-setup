// captions.js: the spoken phrases (vo.js) cut into short caption lines, so a long sentence never runs into the tags
// or off a vertical frame: words are grouped up to `max` characters, breaking after punctuation when it can.
export function chunk(phrases, max) {
  const out = [];
  for (const [b0, b1, words] of phrases) {
    const groups = []; let cur = [], len = 0;
    words.forEach((w, i) => {
      const l = w[0].length + (cur.length ? 1 : 0);
      if (cur.length && len + l > max) { groups.push(cur); cur = []; len = 0; }
      cur.push(w); len += w[0].length + (cur.length > 1 ? 1 : 0);
      // break after a sentence or a clause once the line is half full
      if (/[.:?!,]$/.test(w[0]) && len > max * .5 && i < words.length - 1) { groups.push(cur); cur = []; len = 0; }
    });
    if (cur.length) groups.push(cur);
    groups.forEach((g, i) => out.push([i ? g[0][1] - .1 : b0, i < groups.length - 1 ? groups[i + 1][0][1] - .1 : b1, g]));
  }
  return out;
}
