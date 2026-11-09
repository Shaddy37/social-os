# Model vs harness, Kinetic (GOLD reference for the default style, Nov 9, 2026)

Shadab, Nov 9, 9:23: "this harness reel is good topic so convert this to gstack reel style". Built in Kinetic from the same Puck take as the Classic version (`../harness_explained_vo.py`, now on hold).

- Length 54.8 s, light, AI label ON. Watermark @shadabdoai (from `brand.js`). CTA: "Save this for the next time someone says, just use a better model."
- Judge: LAYOUT PASS. check.py: PASS (1080x1920, 30 fps, loudness ok, caption ok).
- Voice: `work/audio/harness_vo.wav` (Puck, fixed note). Bed: `work/audio/harness_bed.mp3`. Mix: `mix.py` writes `harness_kinetic_mix.wav`.

## Real assets (each with a source line on screen)
| scene | asset | source |
|---|---|---|
| 2, 3 | docs quotes "Without tools, Claude can only respond with text." and "... agentic harness ..." | code.claude.com/docs/en/how-claude-code-works |
| 4 | the agentic loop: gather context, take action, verify results | same docs page |
| 5 | permission modes Auto / Manual / Accept edits / Plan, Shift + Tab | same docs page |
| 6 | paper card: arXiv 2610.04433, Yangze Liu, Zhongyi Han, Shandong University; 5 models, 3 harnesses, 8,032 trials | github.com/YangzeLiu/what-does-a-harness-buy README |
| 6 | tokens before any work 16,581 / 7,025 / 829 | VentureBeat, Oct 23, 2026 |
| 7 | Fig. 1a (`as/fig1a.png`) | the study repo, assets/fig1a_tokens.png |
| 8 | logos Claude, Claude Code, Codex, OpenCode, DeepSeek | `brand/assets/logos/` |

## Files
`reel.js` (scenes + captions), `reel.html` (= `kinetic/template/reel.html`), `brand.js`, `core_a.js`, `core_b.js`, `stars.js`, `mix.py`, `as/`, and the texts: caption, alt, youtube, tiktok, pinterest.
Render: `node instagram/reels/kinetic/render.cjs <this folder> harness_kinetic_silent.mp4`, mux with the mix, `master.py ... vo`, `check.py ... caption.txt vo`.
