# Issue 1: the 5 answers, from real data

Title: **Your first app with an AI agent**. Evergreen. Option C: teach only, no pitch, no price.
Every fact below was checked on its official page on Fri Nov 6, 2026. Re-check prices the day before publishing.

## The path in one line

**Codex (free, in the ChatGPT desktop app) builds a one-file habit tracker, you test it in your browser, Netlify Drop puts it online.** Cost: $0. No terminal, no Git, no API key, no card.

---

## 1. Your first ship (from your GitHub, not invented)

- **Feb 21, 2026:** repo `Shaddy37/Portfolio`, described as "A Modern Style Portfolio Built in Antigravity + Claude code". React + Vite + Tailwind. 3 commits, the last on Mar 11, 2026.
- Then: **AiFloxium site** (repo created Mar 31, 2026, live at ai-floxium.vercel.app), **ApePublish** (Apr 4, 2026), **GoPickStack** (Jul 15, 2026, live at gopickstack.com).
- **Correction:** repository creation and commit dates do not establish when a site went live or which project was Shadab's first agent build. Do not publish the earlier proposed first-person line.
- **Not a writing blocker:** omit the personal origin story. The researched guide can stand on its own; no invented surprise, experience, launch date or testing claim.

## 2. The first app: a habit tracker in one file

**Build:** one habit, a "Done today" button, a streak counter, the last 30 days as a grid. Saved in the browser (localStorage). One `index.html`. No framework, no backend, no database, no login, no API key.

**Why this one (the evidence):**
- Microsoft's official VS Code agent tutorial builds a task app as its first agent project. [VS Code docs](https://code.visualstudio.com/docs/copilot/getting-started)
- Addy Osmani's "build a new app from an empty folder" tutorial uses a habit tracker: "It runs entirely in the browser and saves to localStorage, so there is no database or backend to set up." [Agent Skills tutorial](https://skills.addy.ie/tutorials/new-app/)
- OpenAI's own advice: "start with one useful workflow". [OpenAI Codex use cases](https://developers.openai.com/codex/use-cases/build-and-deploy-internal-apps)
- Single-file outcomes make prompting easier to grasp for beginners. [Show HN: 100 Vibe Coding](https://news.ycombinator.com/item?id=45361426)

**My take:** same difficulty as a to-do list, but you'll actually open it tomorrow, and a streak makes a better screenshot.
**Honest limit to tell readers:** localStorage lives in one browser on one device. Clear your browser data and the streak is gone. Fine for app number one.
**Alternatives:** a to-do list (most common first build), a tip calculator / bill splitter (simplest, but nothing saved).

## 3. Agent + model: Codex first, Claude Code next, OpenCode later

| | Codex | Claude Code | OpenCode |
|---|---|---|---|
| Cheapest way in | **$0**, included on ChatGPT Free and Go | **$20/mo** Pro ($17/mo billed yearly). Not on the free plan | **$0** software. You bring the model (free models exist, several marked limited-time) or OpenCode Go at $10/mo |
| No-terminal option | ChatGPT desktop app (Codex mode), web, VS Code extension | Desktop app, claude.ai/code, VS Code extension | Desktop app (Mac, Windows, Linux) |
| Default model | GPT-5.6 | Claude Opus 5.5 | None, you pick one |
| Limits | Free limits not published. Plus: rolling 5-hour window | Rolling 5-hour window + weekly limit, shared with the Claude app | Depends on the model you pick |

Sources: [Codex on ChatGPT plans](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [Codex pricing](https://developers.openai.com/codex/pricing) · [Claude Code on Pro/Max](https://support.anthropic.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan) · [Claude pricing](https://www.anthropic.com/team) · [Claude Code model config](https://code.claude.com/docs/en/model-config) · [OpenCode download](https://opencode.ai/download) · [OpenCode Go](https://opencode.ai/v2/docs/console/go/) · [OpenCode free models](https://opencode.ai/v2/docs/console/models/)

**Verdict for a total beginner:** Codex, because it's the only one of the three that costs $0 with zero setup decisions, and the desktop app means no terminal.
- **Why not Claude Code first:** the free Claude plan doesn't include it. $20 a month before you know you like building is a big ask, and that's a lot of money in many countries. It's what I use every day, and it's where you go once you hit Codex's free limit.
- **Why not OpenCode first:** the software is free, but on day 1 you have to pick a provider and a model, and the free models rotate. That's a lot of decisions before your first app. Great second tool.

**Scale signals (if you want one line of proof):** Codex has more than 5 million weekly users (OpenAI, Jun 2, 2026, [source](https://openai.com/index/codex-for-knowledge-work/)). OpenCode has 224,881 GitHub stars and Codex has 133,380 (both checked Nov 6, 2026, [opencode](https://github.com/anomalyco/opencode), [codex](https://github.com/openai/codex)).

## 4. Empty folder to live link (the real steps)

1. Make an empty folder on your desktop called `habit-tracker`.
2. Open the ChatGPT desktop app, switch to Codex, sign in (it may ask you to verify a phone number), and pick that folder. [OpenAI help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
3. Paste the first prompt (below). Read the plan it sends back, then say OK.
4. Approve the file it wants to create. Leave approvals on.
5. Double-click `index.html`. Test it: name a habit, press Done, refresh the page, check the streak survived.
6. Ask for one change at a time ("make the button bigger", "add dark mode"), testing after each.
7. Log in at app.netlify.com, open https://app.netlify.com/drop and drag the `habit-tracker` folder in. You get a link ending in `netlify.app` in seconds. No Git needed. [Netlify Drop](https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/)
8. New free Netlify teams can be **private by default**. If friends can't open it, switch the project to public, then open the link in a private window to check.

**Why Netlify for app one:** fewest steps of the four free hosts, no Git, and Netlify's terms allow commercial use on Free. Vercel Hobby and GitHub Pages ban commercial use on their free plans. Cloudflare Pages is the step up later (unlimited free static requests, no card). [Netlify AUP](https://www.netlify.com/legal/acceptable-use-policy/) · [Vercel Hobby](https://vercel.com/docs/plans/hobby) · [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) · [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/)
Netlify Free = 300 credits a month, hard cap, never charged. A tiny app uses almost nothing. [Netlify credits](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/)

**The first prompt (copy this; you run it yourself so it becomes your real first prompt):**

> Build a habit tracker as one file called index.html, with the CSS and JavaScript inside it. I can name one habit. There's a big "Done today" button. Show my current streak in days and a grid of the last 30 days. Save everything in localStorage so it survives a refresh. No frameworks, no backend, no login, no outside libraries. Before you write any code, send me your plan in 5 short bullets and wait for my OK.

The last line is the trick: plan first, then code. Anthropic and OpenAI both teach it. [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

## 5. What breaks, and the fix for each

1. **"Almost right" code from a vague prompt.** 66% of developers say their top AI frustration is answers that are "almost right, but not quite" (Stack Overflow 2025, [source](https://survey.stackoverflow.co/2025/ai)). **Fix:** the plan-first prompt above, and one change per message.
2. **The agent breaks something that worked.** Real cases: Claude Code ran `rm -rf` on a Flutter project (Feb 26, 2026, [issue](https://github.com/anthropics/claude-code/issues/29082)). Codex deleted large files on Windows, and the maintainer said not to use bypass mode on a normal computer (Mar 12, 2026, [issue](https://github.com/openai/codex/issues/14487)). **Fix:** keep approvals on, and make a save point before every big change: copy the folder, or commit it in GitHub Desktop (free, includes Git, Windows and Mac, [docs](https://docs.github.com/en/desktop/overview/about-github-desktop)).
3. **You hit the usage limit mid-task, or the chat gets lost.** OpenAI's own fix: if Codex keeps showing "Context automatically compacted" without progress, start a new chat with a short summary of the goal and what's done. [OpenAI help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) **Fix:** small tasks, and keep a `NOTES.md` in the folder the agent updates.
4. **It works on your laptop, the link shows nothing.** **Fix:** `index.html` must sit at the top of the folder you drop (Netlify's own tip), and check the project is public. [Netlify Drop](https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/)
5. **Leaked keys (for app two, not app one).** 28,649,024 new secrets leaked in public GitHub commits in 2025, up 34%, and Claude Code co-authored commits leaked at about 2x the baseline (GitGuardian 2026, [source](https://www.gitguardian.com/state-of-secrets-sprawl-report-2026)). **Fix:** app one needs no keys by design. When you add one later: `.env` file + `.gitignore`, and if a key ever goes public, revoke it first. [GitHub: storing secrets](https://docs.github.com/en/get-started/learning-to-code/storing-your-secrets-safely)

Optional bigger warning (one line max): in July 2025 a Replit agent wiped a user's production database during a code freeze ([The Register](https://www.theregister.com/software/2025/07/21/vibe-coding-service-replit-deleted-production-database/719783)). That's why save points come before speed.

---

## Screenshots needed (do the 8 steps once, about 30 to 45 minutes)

1. The empty `habit-tracker` folder.
2. The ChatGPT desktop app in Codex mode with the folder picked.
3. Your first prompt typed in, before you send it.
4. Codex's 5-bullet plan reply.
5. The approval prompt where Codex asks to create the file.
6. The finished tracker in your browser, with a streak showing.
7. Netlify Drop with the folder going in.
8. The live `netlify.app` link open on your phone.
Bonus: the project visibility setting, if you had to switch it to public.

Crop out your email and account name. Real screenshots from your own run = the proof readers trust.
