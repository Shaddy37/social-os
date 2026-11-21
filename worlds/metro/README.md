# metro world (built Nov 21, 2026)
A metro map of a journey: steps, roadmaps, "learn X in N days". First used: posts/2026-11-21-ai-roadmap.
- Serpentine line: row 1 left to right, curve, row 2 right to left, curve, row 3 to the terminus. Row colours #6D28D9 / #C026D3 / #EA580C.
- A dark train car moves station to station (translate only), stations light up, the stop card fades in on arrival, a pulse ring (opacity only) marks the current stop.
- Dark title bar = line name + live "STOP n/7" + ON TIME. Ticket stub fills the empty corner (fare, stops, days).
- Cards: DAY chip, Space Grotesk title, one bold clause, a mono resource chip with the real logo or avatar + time.
- DURATION 10, FINAL 8.8 (verdict lands ~8.2). build.py writes metro.html from the stop data; shot.js = poster, rec.js = frames; ffmpeg palettegen 256 colours sierra2_4a, 20fps, ~0.8MB.
