# Reels, Nov 8, 2026: the first approved set (the gold)

Shadab, Nov 8, 10:31: "Holy cow ... the MCP Explained video is crazy" and "MCP Explained, my lock screen and the 1 million users are one of the best". Clean versions approved Nov 8, 11:13 (after the 10:56 clean-up: no progress line, no dots, plain captions, no shake or confetti).

| # | reel | format | script | length | final MP4 (ClickUp) | caption |
|---|---|---|---|---|---|---|
| 1 | MCP explained | F1 VO explainer | `mcp_explained_vo.py` | 55s | https://t9018822343.p.clickup-attachments.com/t9018822343/2d45dc7e-737a-52f0-98e5-256ba0c0da65/1_MCP_Explained_VO.mp4?view=open | `1_mcp_explained_caption.txt` |
| 2 | 3 AI drops this week | F2 VO weekly news | `ai_news_this_week_vo.py` | 51s | https://t9018822343.p.clickup-attachments.com/t9018822343/b2bab786-f87a-5e5a-9b86-5b9e9494037f/2_AI_News_This_Week_VO.mp4?view=open | `2_ai_news_this_week_caption.txt` |
| 3 | 1 million users race | F3 VO stat race | `million_users_vo.py` | 31s | https://t9018822343.p.clickup-attachments.com/t9018822343/6e9a54f6-ac90-5742-9077-0f6a4f4bbe36/3_1M_Users_Race_VO.mp4?view=open | `3_million_users_caption.txt` |
| 4 | Lock screen as a solo dev | F4 text lock-screen story | `lock_screen_text.py` | 22s | https://t9018822343.p.clickup-attachments.com/t9018822343/bf91be52-05bf-53c1-a2af-f6783676c09b/4_Lock_Screen_Text.mp4?view=open | `4_lock_screen_caption.txt` |
| 5 | Git rescue | F5 text terminal rescue | `git_rescue_text.py` | 17s | https://t9018822343.p.clickup-attachments.com/t9018822343/0a666f4d-1771-5c9c-8931-9afb1e5fb073/5_Git_Rescue_Text.mp4?view=open | `5_git_rescue_caption.txt` |

Alt text for all 5: `ALT_TEXT_all_5.txt`.

## Sound files (download into `instagram/reels/work/audio/` with these exact names to re-render)

| file name | what | ClickUp link |
|---|---|---|
| `vo2_mcp.wav` | MCP voiceover, Puck, 53.9s | https://t9018822343.p.clickup-attachments.com/t9018822343/4b57ff0d-5b46-4507-8041-bd454852f93f/generated-speech-08d0b581-38aa-40ba-accd-39368555e9e3.wav?view=open |
| `vo2_news.wav` | AI news voiceover, Puck, 49.6s | https://t9018822343.p.clickup-attachments.com/t9018822343/8a76b876-d5c3-4422-8068-16924015902d/generated-speech-1ecaa23d-0c31-44b4-bcf4-6343e429a3e6.wav?view=open |
| `vo2_users.wav` | 1M users voiceover, Puck, 30.7s | https://t9018822343.p.clickup-attachments.com/t9018822343/3786a69c-2e07-4184-af30-b401d3b2dd67/generated-speech-5a771501-8886-4745-91f0-b5286a7ee247.wav?view=open |
| `bed_mcp.mp3` | light explainer bed, 110 BPM, 30.8s (Lyria 3 Clip) | https://t9018822343.p.clickup-attachments.com/t9018822343/c9a3bdbf-8d34-4a63-b747-3da417ccdbb2/generated-music-097de9f0-b977-41c6-812e-3a0f2f739867.mp3?view=open |
| `bed_news.mp3` | dark news bed, 120 BPM, 27.5s (Lyria 3 Clip) | https://t9018822343.p.clickup-attachments.com/t9018822343/01e25615-abe7-4745-9959-3de85be62ace/generated-music-3e773aa6-4fd0-416b-93b2-7ca99c5870e0.mp3?view=open |

The scripts read `bed_mcp_long.wav` and `bed_news_long.wav`. Make them once (3 copies, 1.5s crossfades):

```
ffmpeg -i bed_mcp.mp3 -i bed_mcp.mp3 -i bed_mcp.mp3 -filter_complex "[0][1]acrossfade=d=1.5[a];[a][2]acrossfade=d=1.5" -ac 1 -ar 48000 bed_mcp_long.wav
ffmpeg -i bed_news.mp3 -i bed_news.mp3 -i bed_news.mp3 -filter_complex "[0][1]acrossfade=d=1.5[a];[a][2]acrossfade=d=1.5" -ac 1 -ar 48000 bed_news_long.wav
```

## Re-render one

```
python instagram/reels/library/2026-11-08/mcp_explained_vo.py prev 4.6 12.8 28.2   (stills in work/prev)
python instagram/reels/library/2026-11-08/mcp_explained_vo.py render              (MP4 in work/out)
python instagram/reels/engine/master.py work/out/reel4_mcp_explained_v2.mp4 work/out/1_MCP_Explained_VO.mp4 vo
python instagram/reels/engine/check.py work/out/1_MCP_Explained_VO.mp4 instagram/reels/library/2026-11-08/1_mcp_explained_caption.txt vo
```

## Facts used (checked Nov 8, 2026)

- MCP open-sourced Nov 25, 2024 (anthropic.com/news/model-context-protocol). 10,000+ active public MCP servers, adopted by ChatGPT, Cursor, Gemini, Microsoft Copilot, VS Code; donated to the Agentic AI Foundation under the Linux Foundation (anthropic.com, Dec 9, 2025). USB-C analogy is the official docs' own.
- GPT-6 Cyber: 48.5% on ExploitGym vs 32.1% for GPT-5.6 Cyber, API + Codex for approved Daybreak Red customers (openai.com, Nov 5, 2026). 948 potential Linux kernel issues, 81 novel Firefox vulnerabilities (TechCrunch, Nov 5, 2026).
- Inkling 2 Small: 594B total, 17B active, Artificial Analysis Index 31, $0.30 / $1.00 per 1M tokens on Tinker, Apache 2.0 weights promised (thinkingmachines.ai, VentureBeat, Nov 5 to 6, 2026).
- Cosmos 3: 4 new open-weight checkpoints, 16B trainable parameters each, driving and robot simulation (NVIDIA on Hugging Face, Nov 5, 2026).
- 1M users: Netflix 3.5 years, Twitter 2 years, Facebook 10 months, Spotify 5 months, Instagram 2.5 months, ChatGPT 5 days, Threads about 1 hour (Statista). 255x = 1,278 days / 5 days.
