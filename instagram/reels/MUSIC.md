# Free music, picked automatically

No credits, no API key, no money. Brain picks the bed for every voiceover reel.

## How it works
1. Brain reads the script and picks a mood (hook energy, topic, pace). Default for tech explainers: lo-fi or light electronic, 85 to 110 BPM, no vocals.
2. Brain searches Openverse (free, no key): `https://api.openverse.org/v1/audio/?q=<mood words>&license=cc0,by&page_size=20`. Keep tracks that are music (not one-shot effects), at least 25 s long (loops get looped) and CC0 or CC BY only.
3. Brain writes the 2 to 4 best into `jobs/music.json` and pushes a mission that runs `python3 scripts/music_pull.py`. GitHub downloads them to `music/inbox/<reel>/` (MP3 + a PNG copy + CREDITS.txt).
4. Brain pulls the PNGs from GitHub into its workbench, unpacks them with `engine/unpack_png.py`, and auditions them by numbers: tempo, loudness, how much energy sits in the voice band (1 to 4 kHz, lower = less clash with the voice), and whether it loops cleanly.
5. The winner is trimmed or looped to the reel length, faded, and mixed under the voice at about -20 dB (gain around 0.08 to 0.12), ducked a little more under the hook.

## Rules
- CC0: no credit needed. CC BY: put the credit line from CREDITS.txt at the end of the caption and in the YouTube description.
- Never repeat a bed used in another posted reel (log it in USED.md).
- Instagram also lets the owner add a track from its own music library at posting time. For text-only reels that is still the default. For voiceover reels the built-in bed is used, and the in-app music stays off or very low.
