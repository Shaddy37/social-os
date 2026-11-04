// scripts/lib/lint-sticker.mjs: the rules every comment image follows (references/COMMENTS.md, "Sticker laws").
// Used by npm run sticker (before it renders anything) and by npm run selftest.
// Returns a list of [problem, fix]. Empty list = clean.
export const STICKER_TYPES = ["repost", "comment", "follow"];
export function lintKeyword(word) {
  const w = String(word || "");
  if (!/^[A-Z0-9]{2,10}$/.test(w)) return [[`keyword "${w}"`, "one word, 2 to 10 capital letters or digits, no spaces (GUIDE, BUILD, UNSLOP)"]];
  return [];
}
export function lintStickers(jobs, R = {}) {
  const out = []; const notes = new Map(); const names = new Set();
  const bad = (m, fix) => out.push([m, fix]);
  for (const j of jobs) {
    const w = j.name || "(no name)";
    if (names.has(w)) bad(`two stickers are called "${w}"`, "give each sticker its own name"); names.add(w);
    if (!STICKER_TYPES.includes(j.type)) bad(`${w}: type "${j.type}"`, `use one of: ${STICKER_TYPES.join(", ")}`);
    if (!j.photo) bad(`${w}: no photo`, "set photo to a file in stickers/photos/");
    const arrows = j.arrows || [];
    if (arrows.length < 1 || arrows.length > 2) bad(`${w}: ${arrows.length} arrows`, "1 arrow (2 only when both hands point), from the fingertip to the button");
    const r = j.note && typeof j.note.r === "number" ? j.note.r : 0;
    if (Math.abs(r) > 8) bad(`${w}: note tilted ${r} degrees`, "tilt the note between -8 and 8");
    const t = j.note && j.note.t;
    if (!t) { bad(`${w}: no note`, "add a handwritten note of 2 to 5 words"); }
    else {
      const flat = String(t).replace(/\n/g, " ").replace(/\s+/g, " ").trim(); const low = flat.toLowerCase();
      const n = flat.split(" ").length; const lines = String(t).split("\n").length;
      if (n < 2 || n > 6) bad(`${w}: note is ${n} words`, "2 to 5 words, like a person scribbling (\"this button, right here\")");
      if (lines > 2) bad(`${w}: note is ${lines} lines`, "2 lines max");
      if (/^[A-Z]/.test(flat)) bad(`${w}: note starts with a capital`, "start lowercase. It is handwriting, not a headline");
      if (/\d/.test(flat)) bad(`${w}: note has a number`, "no numbers on a sticker. Numbers live in the post");
      if (/[#@]|https?:/.test(flat)) bad(`${w}: note has a hashtag, handle or link`, "the note talks to the reader. Links go in the comment text");
      (R.banned_on_graphic || []).forEach(p => { const m = low.match(new RegExp(p, "i")); if (m) bad(`${w}: note says "${m[0].trim()}"`, "no meta words, ever. Say what you would say out loud"); });
      (R.banned_words || []).forEach(b => { if (new RegExp(`\\b${b.replace(/[-]/g, "\\-")}\\b`).test(low)) bad(`${w}: note uses banned word "${b}"`, "rewrite the note"); });
      (R.banned_characters || []).forEach(c => { if (flat.includes(c)) bad(`${w}: note has a dash "${c}"`, "use a comma or a full stop"); });
      if (notes.has(low)) bad(`${w}: same note as ${notes.get(low)}`, "every sticker gets its own line, so rotation never repeats"); notes.set(low, w);
    }
    if (j.type === "comment") lintKeyword(j.keyword).forEach(([m, f]) => bad(`${w}: ${m}`, f));
  }
  return out;
}
