#!/usr/bin/env bash
# Mission rl16 (Dec 6): avatars + live stars + Puck VO for EVALS, VECTOR, FINETUNE, BLOG, FORMS (list reels 167-171, new worlds batch 5).
set -u
M=rl16; LOG=setup/missions/$M-run.log
: > "$LOG"; say() { echo "$*" | tee -a "$LOG"; }
git config user.name brain-bot; git config user.email brain-bot@users.noreply.github.com
push() { for i in 1 2 3 4 5; do git pull -q --rebase origin main && git push -q origin HEAD:main && return 0; sleep 6; done; say "push failed"; }
say "MISSION $M RUN, $(date -u +'%Y-%m-%d %H:%M') UTC"
git add "$LOG"; git commit -qm "mission $M: started"; push
D=/tmp/rl16; rm -rf $D; mkdir -p $D/gh $D/vo
bad=0; for o in EleutherAI LimeSurvey OpenRLHF TanStack TryGhost UKGovernmentBEIS axolotl-ai-cloud baptisteArno chroma-core comet-ml confident-ai facebookresearch formbricks formio gatsbyjs getzola gohugoio hexojs heyform huggingface jekyll lancedb milvus-io ml-explore modelscope openai pgvector promptfoo qdrant react-hook-form rjsf-team shuding surveyjs unslothai vespa-engine vuejs weaviate withastro; do curl -fsSL --max-time 20 "https://github.com/$o.png?size=256" -o $D/gh/$o.png < /dev/null || { bad=$((bad+1)); say "avatar FAIL $o"; }; done
say "avatars $(ls $D/gh | wc -l), failed $bad"
for r in promptfoo/promptfoo comet-ml/opik confident-ai/deepeval openai/evals EleutherAI/lm-evaluation-harness UKGovernmentBEIS/inspect_ai milvus-io/milvus qdrant/qdrant chroma-core/chroma weaviate/weaviate vespa-engine/vespa facebookresearch/faiss pgvector/pgvector lancedb/lancedb unslothai/unsloth modelscope/ms-swift axolotl-ai-cloud/axolotl ml-explore/mlx-lm huggingface/peft huggingface/trl OpenRLHF/OpenRLHF gohugoio/hugo withastro/astro jekyll/jekyll hexojs/hexo getzola/zola TryGhost/Ghost gatsbyjs/gatsby vuejs/vitepress shuding/nextra formbricks/formbricks baptisteArno/typebot.io heyform/heyform LimeSurvey/LimeSurvey formio/formio react-hook-form/react-hook-form rjsf-team/react-jsonschema-form TanStack/form surveyjs/survey-library; do
  curl -fsSL --max-time 20 "https://api.github.com/repos/$r" < /dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print('STARS', '$r', d['full_name'], d['stargazers_count'], 'archived' if d.get('archived') else 'active', (d.get('license') or {}).get('spdx_id'))" | tee -a "$LOG" || say "stars FAIL $r"
done
cp jobs/tts.json /tmp/keep_tts.json 2>/dev/null
cp jobs/tts-rl16.json /tmp/all.json
N=$(node -p 'require("/tmp/all.json").jobs.length')
for i in $(seq 0 $((N-1))); do
  rm -rf /tmp/tts
  node -e 'const a=require("/tmp/all.json");require("fs").writeFileSync("jobs/tts.json",JSON.stringify(a.jobs[+process.argv[1]]))' $i
  timeout 240 python3 scripts/tts_gemini.py < /dev/null 2>&1 | tail -3 | tee -a "$LOG"
  cp /tmp/tts/*.wav $D/vo/ 2>/dev/null
  sleep 15
done
[ -f /tmp/keep_tts.json ] && cp /tmp/keep_tts.json jobs/tts.json
ls -la $D/vo | tee -a "$LOG"
cd /tmp && zip -qr rl16-assets.zip rl16 && mkdir -p /tmp/up_rl16 && cp rl16-assets.zip /tmp/up_rl16/ && cd - >/dev/null
say "zip $(stat -c%s /tmp/rl16-assets.zip)"
bash setup/missions/upload_clickup.sh /tmp/up_rl16 "$LOG" || say "UPLOAD HAD FAILURES"
git checkout -q -- jobs/tts.json 2>/dev/null
git add "$LOG"; git commit -qm "mission $M: run log"; push
