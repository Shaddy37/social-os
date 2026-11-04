---
name: anti-slop
description: Cleans AI slop out of a LinkedIn, X or Facebook draft for Shadab's linkedin-os, using his banned words, banned phrases and voice rules. Use on every caption.md after plain-words and before humanizer and npm run check, or whenever a draft sounds generic, hypey or AI-written.
---

# anti-slop: his words, his detail, no filler

Charlie Hills sells his anti-slop skill inside a paid course. This is our own, built from Shadab's rules:
`brand/SLOP.md` (the AI tells), `brand/rules.json` (banned words, phrases, patterns, claims), `brand/VOICE.md`
(line rules), `brand/REJECTED.md` (every "no").

## Read first

`brand/SLOP.md`, `brand/rules.json`, the "Line rules" in `brand/VOICE.md`, the post's `facts.json` and `brief.md`.

## 5 passes, in this order, on LinkedIn, X post, X thread and Facebook

1. **Banned.** Every word or phrase in rules.json banned_words and banned_phrases: replace it with the plain words
   Shadab would say, or delete the line. No em dashes or en dashes anywhere: use a colon, a comma or a full stop.
2. **Generic to specific.** A line that could sit in anyone's post ("AI is changing how we work") gets swapped for a
   real detail: a named tool, a number from facts.json, or a line from brief.md. No real detail? Delete the line.
3. **Hype.** Cut what a developer friend would roll his eyes at: "insane", "mind-blowing", "the future is here".
4. **Shape tells.** No "It's not X, it's Y", no "not just X, but Y", no "Here's the thing", no 3 adjectives in a
   row, no question as line 1, no "What do you think?" as the ending (end on one specific question).
5. **Claims.** Nothing he has not done: no "I tested" unless brief.md says he ran it, no client results (he has none
   yet), no "I contribute to open source". Proof only from brand/PROOF.md.

## Never

Change a number, a name, a link or a fact. Add a new claim. Touch the ## Comments links or the ## DM offer line.

## Output

The cleaned caption.md, then a short list in chat: `before → after` for every line you changed.
Next: the humanizer skill, then `npm run check -- posts/<folder>`.
