#!/usr/bin/env bash
# shots: real website screenshots with Playwright on GitHub's computer (Brain's sandbox has no internet). Free.
# Usage (brain task): shots:<set>:<name=host,name=host>   -> instagram/assets/shots/<set>/
set -euo pipefail
npm i --no-save --no-audit --no-fund playwright@1.48.2 >/dev/null 2>&1
npx playwright install --with-deps chromium >/dev/null 2>&1
node scripts/shots.mjs "$@"
