# examples/_gold: the perfect post. Copy its shape.

One finished file per world. Most use the 12-repos facts, so you can see how one set of facts becomes
many different posts. `claudecode.json`, `caption.md` and `post.json` come from the shipped unslop post (Nov 4), so
`facts.json` holds both sets. Every file here passes its own content rules (`npm run selftest` proves it). Before you fill any file in a post folder, open its twin here and copy
the structure, the keys and the rhythm. Change the words only.

| your file | copy the shape of |
|---|---|
| brief.md | _gold/brief.md |
| hooks.md | _gold/hooks.md |
| facts.json | _gold/facts.json |
| design.md | _gold/design.md |
| library.json / orgchart.json / leaderboard.json | the same file here |
| terminal.json / receipt.json / split.json | the same file here |
| claudecode.json / circuit.json | the same file here |
| caption.md | _gold/caption.md |

Rendered versions of all six are in `posts/_showcase-12-repos/out/`. Never edit this folder.
