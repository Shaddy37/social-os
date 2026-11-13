# RETENTION.md: stop the scroll (read before every VO reel)

Nov 10, 2026. Shadab: "please focus on the hooks the music the visuals, i am seeing people scroll down immediately, from insights i saw very low rate of views."

## The first 1.5 seconds decide everything
1. Frame 0 is never empty or still. Something is already moving, colored and big on frame 0 (a swarm, a counter racing, a giant number). No fade-ins on the hook.
2. The hook caption is already on screen at frame 0 (first words fully visible), not fading in at 0.25 s.
3. Pattern interrupt: open DARK (deep violet/black, neon gradient text), then hard cut to the light theme on the first scene change with a white flash and a boom. The feed is mostly light; dark stops thumbs.
4. Payoff inside 4 seconds: the shock fact ("8 DAYS", "#1", "$0") lands as a giant gradient slam with a screen shake and a sub-boom by 4 s.
5. Tighten the voice before building: every pause over 0.18 s is cut to 0.18 s (keep ONE 0.3 s dramatic pause before the payoff), then speed it up 1.06x (atempo, pitch kept). Target 40 to 48 s.

## Keep them watching
6. A new visual every 2 to 4 seconds. Camera: slow push inside every scene + a punch (scale bump) on every cut and every number hit (HITS in cfg.js).
7. Sound design is half the retention: sub-boom at 0, riser into the payoff, boom + shake on the payoff, whoosh on every cut, tick on every number and checklist row, chime on the end card.
8. Music: never sleepy lofi under news. Pick the punchiest bed (highest onset flux), start it at its most energetic section, speed it 1.08x, bed RMS about 0.06 with only 45% ducking under the voice so the beat stays audible.
9. Counters, ticks and bars always animate; nothing sits static for more than 2 seconds.

## Still true
- Real assets only (real photos with license credited, real posts, real numbers). Watermark @shadabdoai, new CTA every reel, captions with links on every platform.

Engine: instagram/reels/gstack-light/ (eng.js v2 supports DARK(t), HITS, SHAKE, FLASH in cfg.js). finish.sh masters to -16 LUFS and muxes.

## Nov 13 update
One theme from frame 0 (no dark-to-light hook), numbered n/7 header, locked #7 open loop. Full lesson: RETENTION-LIST-REEL.md
