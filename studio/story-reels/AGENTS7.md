# Agent map reels, second cut (Dec 6): MERGE and AUDIT (reels 178, 180)

Same look as reel 175 CREW (light dotted grid system map, six agent cards, the camera flies into each card, a demo per agent, outlined captions with orange highlight words, tilted stickers). Made spec-driven and given a retention structure.

## What keeps people watching
1. The hook names the end result, not the tools: "every pull request gets checked before you even open it".
2. A progress HUD across the top: six colored bars, one fills per agent, so the viewer always sees how far along it is.
3. One sentence per agent: card zoom, then the demo.
4. Payoff scene: a final card fills with six green checks, then ONE click (Merge, or one command).
5. Tools grid with real avatars and stars, then the CTA: "Comment KEYWORD, and I'll send you the full setup."

## Files
- `studio/list-reels/worlds/agents7.py`: the world. Spec-driven.
- `studio/list-reels/specs/mp_merge.py`, `mp_audit.py`: KW, H0, SENT, SCENES, MINS, PH, AG (six agents: name, tool, owner, stars, color, demo key, five jobs), MAP, STICK, FIN, FINAL, CTA.
- `studio/list-reels/engine/demokit.py` and `engine/align.py`: shared with SHOWCASE3.md (demo scenes and auto-sync).
- `studio/story-reels/b6-assets/`: avatars, logos, timing files.

## Run it
```
export REEL=merge REEL_WORK=<work> ASSETS=<assets>
python3 worlds/agents7.py dur | still <times> out.jpg | chunk a b | audio
```

## Make a new one
1. Pick one job that six free tools can cover end to end (so far: content pipeline, pull request checks, website audit).
2. One agent per tool. Name the agent by its job (Tester, Linter), show the tool as "runs on <tool> ★ stars".
3. Keep the claims to what each README says. The agents never do the final risky step: the human clicks once.
4. Voice, sync, mix, captions and the locked /reels/<keyword> page as in SHOWCASE3.md.

Demo data on screen is made up (test names, findings, scores, the pull request number). Say so in the caption.
