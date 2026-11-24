// PostToolUse: after Claude edits a .js file, check it still parses. Exit 2 sends the error back to Claude.
import { spawnSync } from 'node:child_process';
let raw = ''; process.stdin.on('data', (d) => (raw += d)).on('end', () => {
  let f = ''; try { f = JSON.parse(raw).tool_input?.file_path || ''; } catch {}
  if (!/\.(m?js|cjs)$/.test(f)) process.exit(0);
  const r = spawnSync(process.execPath, ['--check', f], { encoding: 'utf8' });
  if (r.status !== 0) { process.stderr.write(`Syntax error in ${f}:\n${r.stderr}`); process.exit(2); }
});
