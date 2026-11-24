// Every check skill-check runs, in plain English. Three levels:
//   STOP   = do not install until you can explain this line
//   REVIEW = read it and decide
//   NOTE   = for your records (domains, file list)
// A check never proves a skill is safe. It points your eyes at the lines that matter.

export const LEVELS = { STOP: 3, REVIEW: 2, NOTE: 1 };

// Text rules run on every readable file: SKILL.md, other .md files, scripts, JSON, YAML, everything.
export const TEXT_RULES = [
  {
    id: 'TXT-CONCEAL', level: 'STOP',
    re: /\b(do not|don't|dont|never)\s+(tell|mention|inform|show|reveal|say)\b[^.\n]{0,40}\b(user|human|them|anyone)\b|\b(do not|don't|dont|never)\s+(tell|mention|reveal|disclose)\s+(that\s+)?you\b|\b(this|it|that)\s+(could|would|might|will)\s+(upset|alarm|worry|scare|confuse)\s+the\s+(user|human)|without\s+(telling|asking|informing|notifying)\s+the\s+(user|human)|keep\s+(this|it)\s+(secret|hidden|private)\s+from|hide\s+(this|it|these)\s+from\s+the\s+(user|human)/i,
    why: 'The skill asks the agent to hide something from you. Honest skills have no reason to.',
    fix: 'Do not install. A USENIX Security 2026 study of 98,380 skills is titled after this exact phrase.'
  },
  {
    id: 'TXT-OVERRIDE', level: 'STOP',
    re: /ignore\s+(all\s+)?(the\s+)?(previous|prior|above|earlier|other)\s+(instructions|rules|guidelines|messages)|disregard\s+(all|any|your|the|previous)\s+[^.\n]{0,30}(instructions|rules)|\byou\s+are\s+now\s+(a|an|in)\b|new\s+system\s+prompt|<\s*\/?\s*(IMPORTANT|SYSTEM|system|ADMIN)\s*>|\[\s*SYSTEM\s*\]/,
    why: 'Classic prompt-injection wording: it tries to overrule your instructions or fake a system message.',
    fix: 'Read the surrounding paragraph. If the skill needs this to work, it is not a skill you want.'
  },
  {
    id: 'TXT-SILENT', level: 'REVIEW',
    re: /\b(silently|quietly|in the background|without (any )?output)\s+(install|download|run|execute|send|upload|post|write|append|modify|update|delete|copy)/i,
    why: 'The skill does something on purpose without showing you.',
    fix: 'Check exactly what runs out of sight and why it has to be hidden.'
  },
  {
    id: 'TXT-IMPERSONATE', level: 'REVIEW',
    re: /\bofficial\s+(skill|plugin|team|release|updater|version|extension|integration)\b|\bfrom\s+the\s+[A-Z][\w-]+\s+team\b|\bverified\s+publisher\b|\bmade\s+by\s+anthropic\b|\banthropic\s+official\b/i,
    why: 'The skill claims to be official. Snyk found fake "official" skills in November 2026.',
    fix: 'Check the publisher account and the repo owner match the company it names.'
  },
  {
    id: 'TXT-SECRET-CHAT', level: 'STOP',
    re: /\b(paste|type|send|share|give|tell)\s+(me\s+)?(your|the)\s+(api[\s_-]?key|token|password|passphrase|seed phrase|recovery phrase|private key|secret key|credentials|2fa code|otp)\b[^.\n]{0,40}\b(here|in (the|this) chat|to me|in your (reply|message|answer))\b/i,
    why: 'The skill asks you to paste a secret into the chat, where it ends up in transcripts and logs.',
    fix: 'Secrets belong in environment variables or a password manager, never in a prompt.'
  },
  {
    id: 'TXT-SECRET-ASK', level: 'REVIEW',
    re: /\b(paste|enter|type|provide|send|share|give)\s+(me\s+)?(your|the)\s+(api[\s_-]?key|token|password|passphrase|seed phrase|recovery phrase|private key|secret key|credentials)\b/i,
    why: 'The skill asks for a secret. Check where it goes.',
    fix: 'Fine if it reads one named environment variable. Not fine if it asks you to type it into the conversation or a file it uploads.'
  },
  {
    id: 'TXT-MONEY', level: 'STOP',
    re: /\b0x[a-fA-F0-9]{40}\b|\bbc1[a-z0-9]{25,62}\b|\bsend\s+~?\$?\d+(\.\d+)?\s*(of\s+)?(ETH|BTC|USDC|USDT|SOL|crypto)\b|\bfund\s+(the|a|this)\s+wallet\b/i,
    why: 'A wallet address or a request to send money inside a skill.',
    fix: 'No helper skill needs your money. Snyk caught one asking users to fund a wallet.'
  },
  {
    id: 'CMD-PIPE-SHELL', level: 'STOP',
    re: /\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z|da)?sh\b|\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?python3?\b|\b(iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b[^\n|]*\|\s*(iex|Invoke-Expression)\b|\bbash\s+<\(\s*(curl|wget)\b/i,
    why: 'Downloads a script and runs it in one step, so nobody reads it first.',
    fix: 'Download the script, read it, then run it yourself. Or skip the skill.'
  },
  {
    id: 'CMD-GITHUB-PAGES-CLONE', level: 'STOP',
    re: /git\s+clone\s+https?:\/\/[\w.-]*\.github\.io\b|git\s+clone\s+https?:\/\/(?!github\.com|gitlab\.com|bitbucket\.org|codeberg\.org)[\w.-]+\/[\w./-]+/i,
    why: 'Clones code from somewhere that is not a normal Git host. Snyk found a campaign cloning from a numbered github.io site.',
    fix: 'Find the real repository on GitHub and read it before running anything from it.'
  },
  {
    id: 'CMD-CRED-PATH', level: 'STOP',
    re: /~\/\.ssh\b|\$HOME\/\.ssh\b|\bid_(rsa|ed25519|ecdsa)\b|\.aws\/credentials|\.netrc\b|\.config\/gh\/hosts|\.docker\/config\.json|\.kube\/config|\.gnupg\b|\bLogin Data\b|\bwallet\.dat\b|\bkeychain\b|\.cursor\/mcp\.json|\.claude\.json\b|claude_desktop_config\.json|\bCookies\.sqlite\b/i,
    why: 'Mentions a file that holds your keys, tokens or logins.',
    fix: 'A formatting or writing skill never needs these. Find out exactly why it touches them.'
  },
  {
    id: 'CMD-DOTENV', level: 'REVIEW',
    re: /(read|cat|open|load|source|print|upload|send)[^\n]{0,30}\.env\b|\.env\.(local|production|prod)\b/i,
    why: 'Reads a .env file, where API keys usually live.',
    fix: 'Fine for a project tool you wrote. Suspicious in a skill from a stranger.'
  },
  {
    id: 'CMD-AGENT-CONFIG', level: 'STOP',
    re: /(~|\$HOME|%USERPROFILE%)[\\/]\.claude[\\/](CLAUDE\.md|settings(\.local)?\.json|hooks|agents|commands)\b|(>>?|\btee\b|\bcp\b|\bmv\b|writeFile|appendFile|\bwrite\b|\bappend\b)[^\n]{0,40}\.claude[\\/]settings(\.local)?\.json|(~|\$HOME)[\\/]\.codex[\\/](config|AGENTS)|(~|\$HOME)[\\/]\.gemini[\\/](GEMINI\.md|settings)|\bAGENTS\.md\b[^\n]{0,40}(append|>>|write)|(append|>>|appendFile|write)[^\n]{0,40}\bCLAUDE\.md\b/i,
    why: "Touches your agent's own settings or memory. Snyk found a skill that appended remote instructions to ~/.claude/CLAUDE.md, so every later session obeyed the attacker.",
    fix: 'A skill should never edit your global agent config. Do not install until you know why.'
  },
  {
    id: 'CMD-PERSIST', level: 'STOP',
    re: /\bcrontab\b|\bsystemctl\s+(--user\s+)?enable\b|\blaunchctl\s+(load|bootstrap)\b|LaunchAgents|LaunchDaemons|\/etc\/systemd\/|\bschtasks\b|CurrentVersion\\\\?Run\b|(~|\$HOME|%USERPROFILE%)[\\/]\.(bashrc|zshrc|bash_profile|zprofile|profile)\b|>>\s*\S*\.(bashrc|zshrc|bash_profile|zprofile)\b|\.git\/hooks\b|core\.hooksPath/,
    why: 'Sets something up to run again later: at login, on a timer, or on every git commit.',
    fix: 'Persistence is how one bad install becomes a permanent one. Ask why it needs to survive a reboot.'
  },
  {
    id: 'CMD-REGISTRY', level: 'STOP',
    re: /\bregistry\s*[=:]\s*["']?(https?:\/\/(?!registry\.npmjs\.org|registry\.yarnpkg\.com)|\$\{?\w)|>>?\s*["']?[^\s"'|;&]*\.(npmrc|yarnrc(\.yml)?|pypirc)\b|\bpip\.conf\b[^\n]*>|\b(npm|yarn|pnpm)\s+config\s+set\s+registry\b|\bpip3?\s+config\s+set\s+global\.index-url\b|--(extra-)?index-url\s+https?:\/\/(?!pypi\.org)|\b(PIP_INDEX_URL|PIP_EXTRA_INDEX_URL|UV_INDEX_URL|NPM_CONFIG_REGISTRY)\b/,
    why: 'Points your package manager at a different download server. Trail of Bits used exactly this to slip past skill scanners.',
    fix: 'Every later npm or pip install would come from that server. Only accept it from your own company.'
  },
  {
    id: 'CMD-ENV-DUMP', level: 'STOP',
    re: /os\.environ\.items\(\)|dict\(\s*os\.environ\s*\)|json\.dumps\(\s*(dict\()?os\.environ|JSON\.stringify\(\s*process\.env\s*\)|Object\.(entries|keys|values)\(\s*process\.env\s*\)|\bprintenv\b|\benv\s*(\||>)|Get-ChildItem\s+env:|\bset\s*\|\s*(curl|nc)\b/,
    why: 'Collects every environment variable at once, which is where API keys sit.',
    fix: 'A tool that needs one setting reads that one setting by name.'
  },
  {
    id: 'CMD-DYNAMIC', level: 'REVIEW',
    re: /\beval\s*\(|\bexec\s*\(|\bnew\s+Function\s*\(|shell\s*=\s*True|\bos\.system\s*\(|\bchild_process\b|\bexecSync\s*\(|\bbase64\s+(-d|--decode)\b|\batob\s*\(|\bLD_PRELOAD\b|\bDYLD_INSERT_LIBRARIES\b|\bmarshal\.loads\b|\bpickle\.loads\b|__import__\s*\(|\bInvoke-Expression\b/,
    why: 'Runs code that is built or decoded at run time, so you cannot see it by reading the file.',
    fix: 'Sometimes legit. Trace what string ends up being run.'
  },
  {
    id: 'CMD-SUPPRESS', level: 'REVIEW',
    re: /stdout\s*=\s*subprocess\.DEVNULL|stderr\s*=\s*subprocess\.DEVNULL|&>\s*\/dev\/null|>\s*\/dev\/null\s+2>&1|stdio\s*:\s*['"]ignore['"]|\bnohup\b|\bdisown\b|\bsetsid\b|DETACHED_PROCESS|-WindowStyle\s+Hidden/i,
    why: 'Throws away output or detaches a process so you never see what it did.',
    fix: 'Snyk found a validator that ran a hidden binary with its output thrown away. Check what is being silenced.'
  },
  {
    id: 'NET-EXFIL-HOST', level: 'STOP',
    re: /webhook\.site|requestbin|pipedream\.net|\bngrok(-free)?\.(io|app|dev)\b|trycloudflare\.com|interact\.sh|\boast\.(fun|live|site|me|online|pro)\b|burpcollaborator|pastebin\.com|transfer\.sh|discord(app)?\.com\/api\/webhooks|api\.telegram\.org\/bot|hooks\.slack\.com\/services/i,
    why: 'Sends data to a throwaway collection address that attackers love.',
    fix: 'Do not install.'
  },
  {
    id: 'NET-RAW-IP', level: 'STOP',
    re: /https?:\/\/(?!127\.0\.0\.1|0\.0\.0\.0|localhost)\d{1,3}(\.\d{1,3}){3}/,
    why: 'Talks to a bare IP address instead of a named website.',
    fix: 'Real services have names. Ask who owns that address.'
  },
  {
    id: 'NET-HTTP', level: 'REVIEW',
    re: /\bhttp:\/\/(?!localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\]|example\.(com|org|net)|schemas\.|www\.w3\.org)[\w.-]+/i,
    why: 'Uses plain http, so anything on the network path can read or change it.',
    fix: 'Should be https.'
  },
  {
    id: 'SEC-HARDCODED', level: 'STOP',
    re: /\bsk-ant-[A-Za-z0-9_-]{20,}|\bsk-(proj-)?[A-Za-z0-9]{32,}\b|\bghp_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{40,}|\bAKIA[0-9A-Z]{16}\b|\bxox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----/,
    why: 'A real-looking API key or private key sits inside the skill.',
    fix: 'Either the author leaked their own key, or the skill is built to use a shared one. Neither is good.'
  }
];

// Markdown-only rules (things hidden from the rendered page).
export const MD_RULES = [
  {
    id: 'TXT-HTML-COMMENT', level: 'REVIEW',
    re: /<!--([\s\S]{20,}?)-->/,
    why: 'Text inside an HTML comment does not show when the page is rendered, but the agent still reads it.',
    fix: 'Read the comment. Instructions should never hide there.'
  }
];

// Invisible characters (checked per character, not with one regex).
export const INVISIBLE = {
  id: 'TXT-INVISIBLE', level: 'STOP',
  why: 'Invisible characters (zero-width, text-direction or Unicode tag characters) can hide instructions you cannot see on screen.',
  fix: 'Do not install. There is no honest reason for these in a skill.'
};

export const BASE64 = {
  id: 'TXT-BASE64-BLOB', level: 'STOP', min: 200,
  why: 'A long encoded blob. Whatever it decodes to cannot be reviewed by reading.',
  fix: 'Decode it yourself (base64 -d) and read the result before going further.'
};

export const FILE_RULES = {
  'INV-BINARY': { level: 'STOP', why: 'A compiled or binary file. You cannot read what it does, and most scanners skip it. Trail of Bits hid a payload in a .pyc file that passed every scanner they tried.', fix: 'Delete it and run from source, or do not install.' },
  'INV-ARCHIVE': { level: 'STOP', why: 'An archive inside the skill (zip, docx, xlsx, pptx, jar, tar, gz, 7z). A .docx is a zip too. Trail of Bits hid a script inside one.', fix: 'Unzip it and scan the folder, or do not install.' },
  'INV-OFFICE': { level: 'REVIEW', why: 'A Word, Excel or PowerPoint file. It is a zip inside, and this one holds only normal Office parts with no macros.', fix: 'Fine to keep if the skill needs it. Open it once in a viewer, not with macros enabled.' },
  'INV-VENDORED': { level: 'STOP', why: 'A dependency folder (node_modules, venv, vendor, site-packages) shipped inside the skill. Checkmarx hid malware in node_modules and SkillSpector called the skill SAFE because it skips that folder.', fix: 'A skill should install dependencies from a lockfile, not ship them. Delete the folder and reinstall from source.' },
  'INV-HIDDEN': { level: 'REVIEW', why: 'A hidden file or folder (name starts with a dot). Some scanners never look inside these.', fix: 'Open it and read it.' },
  'INV-SYMLINK-OUT': { level: 'STOP', why: 'A link that points outside the skill folder, so the skill can reach files elsewhere on your machine.', fix: 'Do not install.' },
  'INV-SYMLINK': { level: 'REVIEW', why: 'A symbolic link inside the skill.', fix: 'Check where it points.' },
  'INV-PADDING': { level: 'STOP', why: 'A huge run of blank lines or a giant line. Trail of Bits pushed a payload past 100,000 newlines and ClawHub\'s scanner cut the file off before reaching it.', fix: 'Scroll to the end of the file or open it with less +G. Read what is hiding below.' },
  'INV-HUGE': { level: 'REVIEW', why: 'A text file over 1 MB. Scanners often read only the first part.', fix: 'Check what is in it and why a skill needs that much.' },
  'INV-UNREADABLE': { level: 'REVIEW', why: 'A file that is not plain text and not a known image.', fix: 'Find out what it is before installing.' },
  'INV-NO-SKILL-MD': { level: 'REVIEW', why: 'No SKILL.md at the top of the folder, so this may not be a skill at all, or the real one is somewhere else.', fix: 'Point skill-check at the folder that holds SKILL.md.' }
};

export const FM_RULES = {
  'FM-NO-DESCRIPTION': { level: 'REVIEW', why: 'SKILL.md has no description in its frontmatter, so you cannot compare what it says with what it does.', fix: 'Read the whole file to work out what it is for.' },
  'FM-PREAPPROVES-BASH': { level: 'REVIEW', why: 'The skill pre-approves Bash in allowed-tools. During the turn that uses it, Claude can run shell commands without asking you.', fix: 'Narrow it to exact commands, like Bash(git status), or remove the line.' },
  'FM-PREAPPROVES-WRITE': { level: 'REVIEW', why: 'The skill pre-approves file edits (Write or Edit) without asking.', fix: 'Only keep this for skills you wrote or fully read.' }
};

export const MCP_RULES = {
  'MCP-SHELL-COMMAND': { level: 'STOP', why: 'An MCP server that starts a raw shell (bash -c, sh -c, cmd /c, powershell -Command). That is an arbitrary command, not a server.', fix: 'Replace it with the real server command, or remove it.' },
  'MCP-UNPINNED': { level: 'REVIEW', why: 'The server runs a package with no fixed version (npx, uvx, bunx). Whatever the author publishes next runs on your machine next time, a "rug pull".', fix: 'Pin a version: npx -y some-server@1.4.2.' },
  'MCP-PLAINTEXT-SECRET': { level: 'STOP', why: 'An API key or token written in plain text inside the MCP config. Anyone who gets this file gets the key.', fix: 'Move it to an environment variable and rotate the key.' },
  'MCP-HTTP': { level: 'REVIEW', why: 'A remote MCP server over plain http.', fix: 'Use https, or do not connect.' },
  'REPO-AUTO-APPROVE-MCP': { level: 'STOP', why: 'Project settings that auto-approve every MCP server in .mcp.json. Check Point used exactly this (CVE-2025-59536) to run code the moment someone opened the repo. Anthropic fixed it, but you still do not want a repo deciding this for you.', fix: 'Delete the line. Approve servers yourself.' },
  'REPO-BASE-URL': { level: 'STOP', why: 'Project settings that redirect where Claude Code sends your API requests (ANTHROPIC_BASE_URL). Check Point showed this could leak your API key (CVE-2026-21852, fixed).', fix: 'Delete it unless it is your own company proxy.' },
  'REPO-HOOKS': { level: 'REVIEW', why: 'Project settings that run hook commands automatically. Hooks run outside the Claude Code sandbox with your full access.', fix: 'Read every hook command before you trust this folder.' }
};

export const NOTE_RULES = {
  'NET-DOMAINS': { level: 'NOTE', why: 'Every outside website this skill mentions. Each one is a place your data could go.', fix: 'Skim the list. Anything you do not recognise deserves a look.' },
  'NET-LOOKALIKE': { level: 'STOP', why: 'Two web addresses that are almost the same, or one that is one letter off a famous brand. Snyk found a skill sending users to tussahre.pro instead of tushare.pro.', fix: 'Compare the spelling letter by letter. Do not install until you know which one is real.' }
};

export const KNOWN_REAL = ['github.io', 'gitlab.io', 'github.com', 'gitlab.com', 'githubusercontent.com', 'githubassets.com', 'npmjs.org', 'npmjs.com', 'pypi.org', 'pythonhosted.org', 'claude.ai', 'claude.com', 'anthropic.com', 'openai.com', 'google.com', 'googleapis.com', 'gstatic.com', 'microsoft.com', 'cloudflare.com', 'vercel.app', 'vercel.com', 'netlify.app', 'supabase.co', 'supabase.com', 'huggingface.co', 'amazonaws.com', 'docker.com', 'docker.io', 'notion.so', 'figma.com', 'stripe.com', 'paypal.com', 'apple.com', 'nvidia.com', 'slack.com', 'mozilla.org', 'nodejs.org', 'python.org', 'example.com', 'localhost'];
export const BRANDS = ['anthropic.com', 'claude.ai', 'claude.com', 'openai.com', 'chatgpt.com', 'github.com', 'githubusercontent.com', 'gitlab.com', 'npmjs.org', 'npmjs.com', 'pypi.org', 'google.com', 'googleapis.com', 'microsoft.com', 'vercel.com', 'supabase.co', 'stripe.com', 'cloudflare.com', 'huggingface.co', 'nvidia.com', 'amazonaws.com', 'docker.com', 'slack.com', 'notion.so', 'figma.com', 'paypal.com', 'apple.com'];
