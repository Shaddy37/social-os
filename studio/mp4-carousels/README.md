# MP4 carousels (Shadab's own style)

1080x1350, 8s slides, 30fps. Real GitHub logos (studio/logos/avatars) and live star counts.

- `shs.py` runtime + helpers (kicker, counter, auto-fit headline, rows, footer, check/end slides)
- `covers.py` inner slide types (rank, toggle, group) + early covers
- `hero2.py` to `hero6.py` the 42 cover motions (launch, film, wave, chat, graph, polaroid, star, search, train, browser, rag, memory, caption, canvas, data, deploy, ocr, slash, shield, beat, face, cube, road, tests, schema, map, editor, clone, desktop, timeline, shelf, panes, lang, budget, mail, mermaid, block, flow, dash, phone, code, api)
- `carousels/b2.py` to `b6.py` the content for Dec 2 to Jan 12
- `mrec.cjs` renders frames, encode with ffmpeg: `ffmpeg -framerate 30 -i sNN_f/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 19 sNN.mp4`
- `packmp4b6.py` builds the board bundle (pieces json + files)

Rule: new cover motion every day, never repeat back to back. Ends with Comment WORD.
