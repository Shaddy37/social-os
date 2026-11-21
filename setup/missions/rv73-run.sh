#!/usr/bin/env bash
# Mission rv73 (Sat Nov 21): The Vault (database of every piece, re-upload queue, accounts, local video copies).
set -u
M=rv73; LOG=setup/missions/$M-run.log
: > "$LOG"
say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
node --check dashboard/vault-import.mjs && say "vault-import.mjs syntax ok"
node setup/missions/rv73/apply.mjs 2>&1 | tee -a "$LOG"
grep -q 'dashboard/files/vault/\*.mp4' .gitignore 2>/dev/null || { echo 'dashboard/files/vault/*.mp4' >> .gitignore; say ".gitignore: vault videos kept out of git"; }
mkdir -p dashboard/files/vault && [ -f dashboard/files/vault/index.json ] || echo '{}' > dashboard/files/vault/index.json
cat >> dashboard/README.md <<'EOF'

## The Vault (Nov 21)
Open `/assets/vault.html` (sidebar: THE VAULT). The database of every piece on the board: where it went, when, and the files to post it again.
- **Re-upload**: pick a platform. When an old account is retired (Accounts tab), everything that was live on it shows up here, best first (views) or newest. Plan the queue at N a day, then per piece: Download MP4, Copy caption, Cover, DM pack, and Mark re-posted (date + link). Re-posts are saved under `reposts.<platform>` with the account name, so the old history stays.
- **All pieces**: search every title, style and caption, filter by type, platform and state (posted, not posted, lost, skipped), sort by views, export CSV.
- **Everywhere map**: per platform routed / posted / not yet / lost / re-posted, plus pieces posted everywhere and pieces never posted.
- **Accounts**: `board.json -> accounts.<platform>` list. Retire the old one, add the new one. TikTok account 1 was retired on Nov 21 (zero-views account) and account 2 started the same day.
- **Local videos**: download the MP4s once, run `node dashboard/vault-import.mjs ~/Downloads` (matches files to pieces by name, copies to `dashboard/files/vault/`, not in git). `--missing` lists what still has no local copy. The Vault then plays them offline.
EOF
say "README: Vault section added"
echo "rv73 · $(date -u +%Y-%m-%d) · The Vault: database, re-upload queue, accounts, local videos" >> setup/missions/DONE.md
git add -A dashboard setup/missions .gitignore "$LOG" 2>/dev/null
git commit -qm "mission rv73: The Vault"
push
