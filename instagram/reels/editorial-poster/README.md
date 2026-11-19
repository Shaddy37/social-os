# Editorial Poster (code POSTER): NEW style, waiting for the owner's yes

Born Nov 18, 2026 from a reference reel (Vito Corleone tribute, breakdown: references/rea-video/2026-11-18-vito-editorial/BREAKDOWN.md). First build: r58 Jensen Huang (instagram/drafts/2026-11-18-r58-jensen-editorial/). Per STYLES.md rule 5 no agent uses this style until Shadab says yes; then add its row to STYLES.md.

## When
Tribute / legend / origin-story reels about one person or one company: "from X to Y", "they called him...", name revealed at the end.

## The look
- Canvas: off-white paper (#F4F4F2 to #E2E2E0), soft top-left light, faint grain. One theme from frame 0.
- Photos: real, freely licensed, black and white, high contrast. Person = cutout with soft bottom fade and a soft shadow. Objects = framed cards (white border, rounded 10, drop shadow).
- ONE accent colour from the subject's brand (Nvidia green for Jensen). Everything else is ink #111 and greys.
- Type: Nimbus Roman (serif) for setup words, Nimbus Sans Bold for punch words, accent words bold in the accent colour. No italics (owner rule).
- Watermark @shadabdoai small at the top. No Shadab face.

## Motion grammar (signature moves, pick per reel, never the same scene list twice)
1. Word reveal: blur and rise, grey ghost to ink, about 0.16 s apart.
2. Dashed accent selection box with 4 square handles drawn around the hook word.
3. Hero cutout slides to one side and scales up, half off-frame, text on the other side.
4. Prop pops in with a back-ease over a soft grey arc band (calendar countdown, scale, trophy...).
5. Framed card in the centre, then it shrinks to a corner while a full-body cutout points at it.
6. Portrait card with thin + sparkles.
7. Finale: a newspaper front page with perspective tilt settling flat, slow push, the name in the accent colour.
Exits: scale up + blur + fade in 0.26 s. Beat every 2.2 to 2.6 s.

## Retention layer
Frame 0: a 1-8 word hook on a white card, plus the hero already on screen. NEVER a "who is he/she, name at the end" pill (owner Nov 19). Every text line sits on an animated card (slide in, tilt, float); props float and sway. Re-hooks: countdown at about 5 s, newspaper at about 14 s.

## Sound
Puck, directed as a low trailer narrator (VOICE-GEMINI.md), pauses 0.30 s max. Bed: sub drone + 80 BPM heartbeat kick + whooshes on beat changes + countdown ticks + riser into a boom on the newspaper (engine/audio.py, synthesized, no licence needed). Loudness -16 LUFS.

## Run it
```
pip install mediapipe opencv-contrib-python pillow numpy scipy   # fonts: apt install fonts-urw-base35
cd instagram/reels/editorial-poster/engine
# put the licensed photos in assets/ (see the draft README for names)
python3 cut.py j1 j3 j4        # person cutouts (mediapipe + guided filter)
python3 prep.py                # BW, fades, shadows, framed cards
python3 audio.py               # bed.wav
for k in 0 1 2 3 4 5; do python3 render.py frames $((k*95)) $(((k+1)*95)) & done; wait
ffmpeg -framerate 30 -i frames/f%04d.jpg -i bed.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -af loudnorm=I=-16:TP=-1.5 -shortest out.mp4
```
A new reel = copy render.py, change the T beat list, the Blocks (words + start times) and the props. Times follow the VO once it exists.
