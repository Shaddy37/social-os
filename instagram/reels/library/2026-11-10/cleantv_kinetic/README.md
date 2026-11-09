# Clean Your TV: Claude Code removes the ads from a smart TV (Kinetic, light, 58.4 s)

Asked by Shadab, Nov 9, 9:55: "make it claude code now make people tv customize ... collect assets of real tv screens that was before and after and everything about that skill or system ... explain it ... and tell how peoplw can do it too".
Status: built, LAYOUT PASS, check.py PASS, QA watched (v2 fixed an end-card crossfade). Final MP4 + texts are on the ClickUp distribution board (reel 21). Real screenshots are kept as they are (Nov 9, 10:29: "do not blur").

## Facts (read Nov 9, 2026)
- Oct 17, 2026: Gathin T. (@gathint on X, GitHub Gathin23, id 94786511) posted a before/after of his parents' Xiaomi TV: "It was showing a sponsored ad before you could even get to Netflix. Gave Claude Code the model number, it found the TV on wifi, removed 25 Xiaomi packages and wrote a new launcher. Looks like an Apple TV now lol" (quoted by Decrypt, Oct 20, 2026). 8.6M views (repo README).
- Repo: github.com/Gathin23/cleanyourtv (tv-vibehack until Oct 19). 54,853 stars, 7,062 forks. #1 trending repo of the week Oct 19 to 25 (Trendshift).
- 457 TV models, 122 brands, 31 languages, 572 KB launcher, 412 articles from 54 countries (README, numbers as of Oct 31).
- How: Android's debug bridge (ADB) over Wi-Fi; back up, `pm disable-user` (switched off, not uninstalled), install a small native launcher. No root. `tools/restore.sh` undoes it.
- Do it: TV Settings > Device Preferences > About > press Build 7 times > Developer options > USB debugging on. Clone the repo, open it in Claude Code, paste PROMPT.md with your TV model, accept "Allow USB debugging?". About 15 minutes. Also Codex, Gemini CLI, Antigravity CLI.
- Limits: Android TV / Google TV only (Fire TV: debloat half only). Samsung Tizen, LG webOS, Roku, Vizio, Hisense VIDAA: not supported (cleanyour.tv/not-android). Network ADB on port 5555 is unencrypted: switch debugging off after.
- Press: Decrypt (Oct 20, Jose Antonio Lanz), The Verge (Oct 23, John Higgins), CBC (Oct 25).

## Beat sheet
| scene | seconds | picture | real asset |
|---|---|---|---|
| 0 hook | 0 to 6.85 | TV frame with the BEFORE screen, Claude Code chip, 8.6M views counter | `as/before.jpg` (cut from the repo's docs/card.jpg) |
| 1 before | 6.85 to 11.55 | red box on the Sponsored ad, Netflix boxed as app no. 7 | before.jpg |
| 2 after | 11.55 to 16.85 | slider wipe to AFTER, green box on Netflix (first tile), launcher + aurora theme, quote card | after.jpg, home.png, aurora.jpg, gathin.png |
| 3 how | 16.85 to 25.3 | Claude Code card to mini TV over ADB, terminal: adb connect, pm disable-user, 25-app counter, new launcher (572 KB) | claudecode.svg, home.png |
| 4 repo | 25.3 to 31.5 | repo card (banner, avatar, 54,853 stars, 7,062 forks), #1 trending badge | banner.png, gathin.png, trending.png |
| 5 numbers | 31.5 to 38.0 | 457 / 122 / 31 tiles, featured-in strip, no root / nothing deleted / one-command undo | featured.jpg |
| 6 step 1 | 38.0 to 44.3 | Settings breadcrumb, Build tapped 7/7, "You are now a developer!", USB debugging on | |
| 7 step 2 | 44.3 to 50.7 | terminal: git clone, cd + claude, paste PROMPT.md; PROMPT.md card; 15 minutes | |
| 8 limits | 50.7 to 54.6 | Android TV / Google TV vs Samsung Tizen / LG webOS / Roku, USB debugging off, port 5555 line | |
| 9 end | 54.6 to 58.4 | clean launcher in a TV frame + face, name, handle | home.png, face.png |

CTA: "Send this to whoever still scrolls past an ad to open Netflix." Corner logos: Claude.

## Files
- `reel.js` (scenes + CAPS), `extra.css` (this reel's styles; mission 20 builds `reel.html` = kinetic template + extra.css), `mix.py`, `script.txt` (the Puck prompt), texts: caption, alt, tiktok, pinterest (youtube.txt is built from caption.txt).
- Audio: `work/audio/cleantv_vo.wav` (Puck, 57.64 s, transcribed, no dropped lines) and `cleantv_bed.mp3` (fresh lo-fi bed, 90 BPM) are on the ClickUp board with the final MP4.
- Rebuild: `node instagram/reels/kinetic/shot.cjs <this folder> audit`, then render, mux with cleantv_mix.wav, `master.py ... vo`, `check.py ... vo`.
