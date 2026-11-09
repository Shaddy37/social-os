# Free music, picked automatically

No credits, no paid API, no money. Brain picks the bed for every voiceover reel.

## One-time setup (owner)
1. ClickUp: avatar > Settings > Apps > Generate an API token.
2. GitHub: this repo > Settings > Secrets and variables > Actions > New repository secret `CLICKUP_TOKEN`.
3. Create a task called Music Inbox and put its ID in `jobs/music.json` (`clickup_task`).

## How it works
1. Brain reads the script and picks a mood (hook energy, topic, pace). Default for tech explainers: lo-fi or light electronic, 85 to 110 BPM, no vocals.
2. Brain searches Openverse (free, no key): `https://api.openverse.org/v1/audio/?q=<mood words>&license=cc0,by&page_size=20`. Keep music (not one-shot effects), at least 25 s long (loops get looped), CC0 or CC BY only.
3. Brain writes the 2 to 4 best into `jobs/music.json` and pushes a mission that runs `scripts/music_pull.py` then `setup/missions/upload_music.sh`. GitHub downloads them and uploads the MP3s to the Music Inbox task, plus a credits comment. Audio never goes into git.
4. Brain loads the MP3s from the task and auditions them by numbers: tempo, loudness, energy in the voice band (1 to 4 kHz, lower = less clash with the voice), and whether it loops cleanly.
5. The winner is trimmed or looped to the reel length, faded, mixed under the voice at gain 0.08 to 0.12 and ducked a little more under the hook.

## Rules
- CC0: no credit needed. CC BY: put the credit line from music/picks/<reel>.txt at the end of the caption and in the YouTube description.
- Never repeat a bed used in another posted reel (log it in USED.md).
- Text-only reels still get Instagram's in-app music at posting time. Voiceover reels use the built-in bed.
