# Story reels (explainer style, not lists)

Built Dec 4 from a reference reel that holds attention to the end. Two finished examples:
- `explainer.py` = reel-146 UNLIMITED ("Did you know one Claude skill can make unlimited animated reels?")
- `director.py` (+ `dhead.py` helpers) = reel-147 DIRECTOR (Lemo-Opuscar, real demo films, CC BY 4.0 credit on screen)

## The formula (copy this, change the topic)
1. Hook = a question that sounds impossible: "Did you know one free X can do Y?" Frame 1 already shows the payoff
   (headline ghosted in grey, words turn ink as they are spoken, a counter ticking, real footage cards).
2. Show how it works: a Claude Code terminal types ONE real prompt, then real output appears.
3. Flip the belief: "Not a video AI. Code." (or "not one frame from a video model"). One card, one flip.
4. Variety burst: 4-5 real examples, one per short sentence, card swaps with a whoosh each.
5. Twist / proof: "this reel was made by it" (editor timeline with the real voice waveform) or a real star chart.
6. Real numbers only (stars, counts, dates you can prove). No invented views or clients.
7. CTA: one keyword ("Comment UNLIMITED") + DM page gopickstack.com/reels/<keyword>.
Something moves every 1-2 s and every move has a sound (pop, whoosh, tick, ding). Brand: white dot grid, Inter,
violet #7C3AED, magenta #DB2777, orange #F97316, pixel mascot, @shadabdoai. No face, no emojis in visuals.

## How to make one
1. Write 12-15 short sentences (script.json). Puck voice via a social-os mission (jobs/tts.json, one job, parts:
   HOOK / BODY with `<short pause>` between sentences / CTA). Free tier is about 10 requests a day.
2. Map pauses (`python3 gaps.py vo.wav`), write `<name>_segs.json`: one entry per sentence
   `{t0,t1,text,parts:[[t0,t1,phrase],...]}` (parts = phrases split at commas so word timing is exact).
3. Put real footage frames in `clips/<id>/%04d.jpg` (ffmpeg -vf fps=30,scale=540:960) and thumbs.
4. Copy explainer.py or director.py, rewrite the scenes for the new sentences (scene functions key off `wt(sentence, 'word')`).
5. `still t1,t2,...` to check, then `render 0 N` in 4 parallel chunks, concat, mix with a quiet bed from music/.
