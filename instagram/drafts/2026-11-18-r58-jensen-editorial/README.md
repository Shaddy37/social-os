# r58 Jensen Huang: dishwasher to $5 trillion (Editorial Poster v1, from the Vito reference)

Status (Nov 18, 2026): text-only cut BUILT, 19 s, 1080x1920. VO pending (Brain's AI credits ran out mid-build). Waiting for Shadab's yes on the style and the reel.
- MP4 (text-only + synthesized bed, -16 LUFS): https://t9018822343.p.clickup-attachments.com/t9018822343/f6ba4caf-9804-5201-98e1-1de8f5480854/r58_jensen_editorial_poster.mp4?view=open
- Frame sample: https://t9018822343.p.clickup-attachments.com/t9018822343/9b0415d5-7578-5150-9caf-c55a37f44d4a/r58_cover_1080x1920.jpg?view=open
- Breakdown of the reference: references/rea-video/2026-11-18-vito-editorial/BREAKDOWN.md
- Engine: instagram/reels/editorial-poster/engine/

## Script and timing (text-only build)
| t | on screen | words |
|---|---|---|
| 0.0 | hook "Dishwasher to $5 trillion." + BW Jensen cutout | He started out washing DISHES. (green dashed selection box) |
| 2.4 | cutout slides left, open-loop pill WHO IS HE? NAME AT THE END | Then he planned a company in a Denny's booth. |
| 5.0 | DAYS LEFT calendar counting 99 to 30 on a grey arc | Thirty days from broke was his only motto. |
| 7.6 | RIVA 128 chip card, caption "RIVA 128, 1997. The chip that kept the lights on." | A gaming chip saved the company. |
| 9.8 | card shrinks top-left, full-body cutout pointing at it | Then it powered the AI boom. |
| 12.0 | framed BW portrait + sparkles | They called him the man in the leather jacket. |
| 14.4 | newspaper BREAKING NEWS / NVIDIA HITS $5 TRILLION settles flat, boom | History remembers the name Jensen Huang. |
| 16.9 | small CTA under the paper | Send this to the friend who thinks their first job decides everything. |

## VO (Google AI Studio, Generate speech, free on his Gemini Pro)
Model gemini-3.8-flash-tts, voice Puck.
Style field: Low, resonant movie-trailer narrator telling a legend's story. Controlled chest voice, quiet awe, never shouty or salesy. Steady and a little slow. The final name slower, with weight.
Text:
```
<breath> He started out washing DISHES.
Then he planned a company... in a Denny's booth.
Thirty days from broke was his only motto.
A gaming chip saved the company.
Then it powered the AI boom.
They called him the man in the leather jacket.
History remembers the name... Jensen Huang.
```
After the WAV lands: cut pauses to 0.30 s (four-styles/engine/tighten.py), map phrase starts (engine/own_voice.py probe), set T and every Block start time in render.py to the VO, rerun audio.py with the new CUTS/BOOM, render, mix the bed quiet under the voice (about -18 dB), loudnorm -16 LUFS.

## Caption (Instagram)
Jensen Huang went from washing dishes at Denny's to running the first $5 trillion company. Nvidia's whole story in 19 seconds.
Send this to the friend who thinks their first job decides everything.
#jensenhuang #nvidia #ai #techhistory
Photos: Office of the President ROC (CC BY 2.0), NVIDIA Taiwan (CC BY 2.0), Anders Eidesvik (CC BY-SA 4.0), RIVA 128 by Hyins (public domain), via Wikimedia Commons.

Alt text: Black and white editorial reel about Jensen Huang: his cutout, a calendar counting down to 30 days left, the RIVA 128 chip, a framed portrait in his leather jacket, and a newspaper front page reading NVIDIA HITS $5 TRILLION.

## Assets (Wikimedia Commons, all free licences)
| file in assets/ | Commons file | licence | used for |
|---|---|---|---|
| j1.jpg | Jensen_Huang_20231109.jpg (Office of the President, ROC) | CC BY 2.0 | hero cutout |
| j3.jpg | Jensen_Huang_at_Computex_Taipei_20160531b.jpg (NVIDIA Taiwan) | CC BY 2.0 | full-body pointing cutout |
| j4.jpg | Jensen_Huang_at_Computex_Taipei_20160531c.jpg (NVIDIA Taiwan) | CC BY 2.0 | newspaper photo |
| js.jpg | Jensen_huang_stanford_2026-04-30_008.jpg (Anders Eidesvik) | CC BY-SA 4.0 | framed portrait |
| riva.jpg | RIVA_128_NV_GPU.jpg (Hyins) | public domain | chip card |

## Facts (law 1)
- First job at 15 washing dishes at a Denny's in Portland; Nvidia dreamed up in a San Jose Denny's booth in 1993: CNN, Nov 11, 2026 (kq2.com syndication); Fortune, Jul 31, 2026.
- "30 days from going out of business", a phrase he has used for 33 years: Fortune, Jul 31, 2026 (quoting The Joe Rogan Experience).
- RIVA 128 shipped 1997 and saved the company after the NV1 near-death: widely reported (lieftech.dev founder story, Jun 22, 2026; CNN Nov 11, 2026 on the near-bankruptcy and Sega's $5M lifeline).
- First company to hit $5 trillion, Oct 29, 2025: Reuters, TechCrunch, WSJ.

## Motifs (add to instagram/USED.md on his yes)
BW Jensen cutout with green dashed selection box on DISHES., Denny's booth line, DAYS LEFT calendar 99 to 30 on a grey arc, RIVA 128 card "The chip that kept the lights on.", card shrinking to a corner while he points at it, framed leather-jacket portrait with + sparkles, newspaper BREAKING NEWS / NVIDIA HITS $5 TRILLION (Oct 29, 2025), pill WHO IS HE? NAME AT THE END, hook "Dishwasher to $5 trillion." CTA: "Send this to the friend who thinks their first job decides everything." Bed: synthesized drone + heartbeat + boom (engine/audio.py). Topic used: Jensen Huang life story.
