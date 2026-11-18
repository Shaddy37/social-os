# r58 v2: voiced long cut (Nov 18, 2026)

Owner asked: 50+ s, remove the "WHO IS HE? NAME AT THE END" pill, use the brand gradient, owner records the voice.

- **Final MP4 (65.7 s, voiced):** https://t9018822343.p.clickup-attachments.com/t9018822343/02da4d69-0332-5033-9efd-72b0bbdfa6af/r58_jensen_final_voiced.mp4?view=open
- Text-only 53 s preview (before VO): https://t9018822343.p.clickup-attachments.com/t9018822343/4c736f9b-6328-5d7b-a9d8-4bc10791f887/r58_jensen_v2_53s_gradient.mp4?view=open
- VO script file: https://t9018822343.p.clickup-attachments.com/t9018822343/4563cfd7-9e82-5312-8c44-92280482dd04/r58_jensen_VO_script.txt?view=open
- Owner VO take: "Generated Audio November 18, 2026 - 10_39AM.wav" (raw 71.6 s, Puck, gemini-3.8-flash-tts), sent to Brain in ClickUp chat.

## What changed from v1 (19 s)
- Accent color: Nvidia green replaced by the brand gradient #6D28D9 -> #C026D3 -> #EA580C (same as kinetic gk.css). Used on accent words, the DISHES dashed box, year chips, the CUDA bar, the GPU letterforms and the $5 TRILLION stamp.
- Open-loop pill removed (owner). Re-hook instead: a gradient year chip at the top flips every beat: AGE 15, 1993, 1996, 1997, 1999, 2007, 2012, 2016, 2022, TODAY, OCT 29, 2025.
- 13 beats instead of 7. New drawn props: GPU dictionary card, CUDA kernel.cu typing card + usage bars, 2x GTX 580 -> AlexNet, DGX-1 with Jensen's real inscription to OpenAI, ChatGPT card + chip grid, $5 TRILLION stamp slam, name reveal on the hero cutout, voiced CTA.
- Frame-0 hook (not spoken): "Dishwasher to $5 trillion." Voice starts at 0.03 s.

## Audio
- Pauses over 0.3 s cut to 0.3 s, lead silence trimmed, tempo 1.0 (no speed-up). 71.6 s raw -> 64.3 s.
- Bed: synthesized drone + heartbeat + whooshes on every cut + countdown ticks + riser into a boom on "TRILLION". Sidechain-ducked under the voice.
- Master: -16.3 LUFS integrated, -1.4 dBFS peak. No silent stretch over 0.6 s.

## Sync method (repeatable)
1. `timing.py` (this folder): silencedetect -> cut plan -> vo_cut.wav + vo_timing.json (line starts from the transcript, word times spread by characters inside each line, then warped through the cuts).
2. The renderer reads vo_timing.json: each scene starts 0.12 s before its first VO line; each on-screen word reveals on its VO word; the CUDA bars land on "Almost no one", AlexNet on "trained", the stamp on "TRILLION".

## Facts added in v2 (sources)
- AlexNet trained on two GTX 580s, 2012: NVIDIA blog (Jensen Huang, Oct 24 2016); Tom's Hardware Dec 6 2025.
- CUDA built into every GPU sold, gamers subsidised it for years: New Scientist, Nov 12 2026.
- First DGX-1 hand-delivered to OpenAI, Aug 2016, inscription "To Elon and the OpenAI Team! To the future of computing and humanity. I present you the world's first DGX-1!": Fortune, Feb 22 2024.
- GeForce 256 marketed as the first GPU, 1999: NVIDIA.
- On-screen year chip says 2007 for CUDA (public release); it was announced Nov 2006.

## Still to do on owner yes
- Add r58 motifs to instagram/USED.md (list in README.md here) and the Editorial Poster row to STYLES.md.
- Captions + credits: README.md here (photo credits are required for the CC BY / CC BY-SA photos).
