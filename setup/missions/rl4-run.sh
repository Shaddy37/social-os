#!/usr/bin/env bash
# Mission rl4 (Nov 29): avatars for 7 list reels (WINDOWS ANDROID EXTENSIONS HOMELAB GAMEDEV APP DATA) + Puck VO (7 requests).
set -u
M=rl4; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl4; rm -rf $D; mkdir -p $D/gh
ok=0; bad=0
for o in 9001 Anarios AntennaPod AutoHotkey CatimaLoyalty ChrisTitusTech ClearURLs ClickHouse CorentinTh Droid-ify EFForg File-New-Project Flow-Launcher FossifyOrg FyroxEngine Genymobile ImranR98 JunkFood02 KDE Kanaries Kareadita KilledByAPixel LGUG2Z LMMS LawnchairLauncher LegendApp LibreSprite Lissy93 M2Team M66B Mahmud0808 MuntashirAkon NginxProxyManager Nozbe OctoLinker Orama-Interactive PrefectHQ Raphire RikkaApps ScoopInstaller ShareX Stirling-Tools TanStack TeamNewPipe TrackerControl TranslucentTB actualbudget advplyr airbytehq ajayyy anilbeesetti apache aseprite bevyengine caddyserver callumlocke chartjs cocos code-charity colyseus d3 dagster-io darkreader deckerst defold duckdb erincatto evidence-dev excaliburjs expo fastlane fatedier files-community firefly-iii flutter gethomepage getsentry ghostfolio gildas-lormeau gluestack glzr-io go-vikunja godotengine gotson grafana heroiclabs home-assistant igrigorik immich-app ionic-team iorate jellyfin jrouwe jupyterlab kaplayjs kestra-io kiwix kopia liabru libre-tube libredirect lightdash localsend lottie-react-native louislam love2d mapeditor mealie-recipes metabase microsoft mihonapp mobile-dev-inc mozilla n4ze3m nativewind navidrome netdata nextcloud o3de observablehq obsidianmd openstyles organicmaps ovity pandas-dev phaserjs philc photoprism pixijs plotly pmndrs portainer pygame quarto-dev questdb rainmeter ramensoftware raysan5 react-hook-form react-navigation recharts reduxjs refined-github restic sabrogden shorebirdtech sienori software-mansion stride3d syncthing tamagui termux timescale traefik valinet violentmonkey vuejs wg-easy xanderfrangos zhanghai; do
  if curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o "$D/gh/$o.png" < /dev/null; then ok=$((ok+1)); else bad=$((bad+1)); say "avatar FAIL $o"; fi
done
say "avatars ok=$ok bad=$bad"
rm -rf /tmp/tts; cp jobs/tts.json /tmp/all.json
for i in 0 1 2 3 4 5 6; do
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -5 | tee -a "$LOG"; sleep 20
done
cp /tmp/all.json jobs/tts.json
mkdir -p $D/vo; cp /tmp/tts/*.wav $D/vo/ 2>/dev/null; ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl4-assets.zip rl4 && mkdir -p /tmp/up_rl4 && cp rl4-assets.zip /tmp/up_rl4/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl4-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl4 "$LOG" || say "UPLOAD HAD FAILURES"
git add "$LOG"; git commit -qm "mission $M: run log"; push
