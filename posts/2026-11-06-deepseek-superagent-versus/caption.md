## LinkedIn
Your coding agent waits for you to type.
DeepSeek just open-sourced one that sits in your team's chat.
I read the docs. Here's the honest difference.

It's called dsh-superagent. DeepSeek's Harness team put it on GitHub on Oct 31, MIT license.
It listens to GitHub and Feishu. A teammate @mentions it, it opens a ticket, works in its own folder, and answers in the thread, for example with a pull request.

Here's how it stacks up against Claude Code and Codex 👇

✦ The one you use now
↳ You type a prompt in your terminal
↳ It sees your repo and your chat
↳ You review the code and push it

✦ DeepSeek's
↳ A teammate asks in the thread, or a rule the team wrote lets it start
↳ Every message on its job reaches it as context
↳ One ticket per job, each with its own session and folder

The part I like most is the default.
Proactive work starts in "observe" mode. It logs what it would have taken on, and takes nothing.
DeepSeek's own docs say: start in observe, switch to auto after you review what it logged.

The part I'd watch: it's a research prototype, and DeepSeek says plainly it's not an official product.
"An agent that can act for a whole team can also waste a whole team's attention." Their words, not mine.

My take: let it watch first. Never let it merge alone.
That's the rule I run with my own agents. Agents read, every write waits for me.

Follow for the daily breakdown.

P.S. Would you let an agent pick up work from your team chat?

## Comments
C1 (right after posting, attach out/deepseek-c1.jpg): The repo, if you want to read it yourself. Start with doc 002, it's the one that explains observe mode:
https://github.com/deepseek-ai/dsh-superagent-prototype

TechNode's write-up: https://technode.com/2026/11/02/deepseek-team-open-sources-proactive-coding-agent-research-prototype/

C2 (about 45 minutes, attach out/deepseek-repost.jpg): Know a team that wants an agent in their chat? Repost this for them ♻️

C3 (optional, about 3 hours, attach stickers/out/follow-1.jpg): Bonus: even the setup is done by an agent. The README tells you to ask your coding agent: "Read SETUP.md in this repository and set up dsh-superagent with me." It asks one short question at a time, then installs everything. Try it on a test repo first. Follow me for more real AI builds: the system, the prompts, and what broke.

## X post
deepseek open-sourced a coding agent that lives in your team chat, not your terminal. github + feishu, one ticket per job, replies with a PR.

best part: proactive mode starts in observe. it logs what it would take, takes nothing.
