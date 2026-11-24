import fs from 'node:fs';
import path from 'node:path';

const targetDir = path.resolve(process.argv[2] || '.');
if (!fs.existsSync(targetDir)) {
  console.error('Directory not found:', targetDir);
  process.exit(2);
}

const approxTokens = (text) => Math.ceil((text || '').length / 4);
let totalFixed = 0;

console.log(`=== CLAUDE CODE STARTUP TAX AUDIT (${path.basename(targetDir)}) ===\n`);
console.log('1. Always-on instruction files:');
for (const fname of ['CLAUDE.md', 'AGENTS.md', 'GEMINI.md', '.cursorrules']) {
  const full = path.join(targetDir, fname);
  if (fs.existsSync(full)) {
    const raw = fs.readFileSync(full, 'utf8');
    const lines = raw.split(/\r?\n/).length;
    const toks = approxTokens(raw);
    totalFixed += toks;
    const status = lines > 150 ? '[WARN: trim under 120-150 lines]' : '[OK]';
    console.log(`   - ${fname.padEnd(14)} ${String(lines).padStart(4)} lines (~${toks.toLocaleString()} tokens) ${status}`);
  }
}

console.log('\n2. MCP configuration (.mcp.json):');
const mcpPath = path.join(targetDir, '.mcp.json');
if (fs.existsSync(mcpPath)) {
  try {
    const mcp = JSON.parse(fs.readFileSync(mcpPath, 'utf8'));
    const servers = Object.keys(mcp.mcpServers || {});
    // Conservative average ~2,500 tokens per MCP server schema
    const estMcp = servers.length * 2500;
    totalFixed += estMcp;
    const flag = servers.length > 2 ? '[HIGH: keep <= 2 active per repo]' : '[OK]';
    console.log(`   - ${servers.length} server(s): ${servers.join(', ') || 'none'} (~${estMcp.toLocaleString()} est. schema tokens) ${flag}`);
  } catch (err) {
    console.log('   - .mcp.json exists but failed to parse:', err.message);
  }
} else {
  console.log('   - No .mcp.json found [OK: zero MCP overhead]');
}

console.log('\n3. On-demand skills (.claude/skills/):');
const skillsDir = path.join(targetDir, '.claude', 'skills');
if (fs.existsSync(skillsDir)) {
  const entries = fs.readdirSync(skillsDir, { withFileTypes: true }).filter(d => d.isDirectory());
  let descTokens = 0;
  for (const d of entries) {
    const sk = path.join(skillsDir, d.name, 'SKILL.md');
    if (fs.existsSync(sk)) {
      const head = fs.readFileSync(sk, 'utf8').split(/\r?\n/).slice(0, 12).join('\n');
      descTokens += approxTokens(head);
    }
  }
  totalFixed += descTokens;
  console.log(`   - ${entries.length} skill(s) -> ~${descTokens.toLocaleString()} frontmatter tokens [OK]`);
} else {
  console.log('   - No .claude/skills/ folder found');
}

console.log(`\nESTIMATED FIXED STARTUP TAX: ~${totalFixed.toLocaleString()} tokens/turn`);
if (totalFixed > 6000) {
  console.log('VERDICT: Bloated prefix. Move niche docs to .claude/skills/ and disable idle MCP servers.');
} else {
  console.log('VERDICT: Lean setup. Focus next on /clear between tasks and subagents for heavy reads.');
}
