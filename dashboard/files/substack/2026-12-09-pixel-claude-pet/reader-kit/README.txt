Pixel Claude pet (reader kit)

Lane 1, build it: paste prompt.txt into Claude Code, read the JSON it shows, type Go.

Lane 2, use my tested build:
1. Copy the 4 files in reference-build/ into ~/.claude/pet/
2. Preview the hooks:   node ~/.claude/pet/install.js
3. Install them:        node ~/.claude/pet/install.js --go   (backs up settings.json first)
4. Restart Claude Code, then start the pet:  node ~/.claude/pet/server.js
5. Open http://127.0.0.1:4777 in Chrome or Edge and click Pop out.
Remove:                 node ~/.claude/pet/install.js --remove   (keeps your own hooks)

Needs Node 18 or newer. Nothing leaves your laptop.
