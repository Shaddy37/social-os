# Your first app with an AI agent

Build a habit tracker with Codex, check that it works, and give it a public link. No coding background required.

OpenAI includes Codex on ChatGPT Free. Netlify has a free hosting plan. That gives you a way to build and share a small web app without buying a subscription first.

The part I would spend time on: checking what the agent made.

A button can look finished and still count the same day twice. An app can open on your laptop and lose its data after a refresh. A link can work for you because you're signed in, then refuse to open for your friend.

This guide takes you through those checks, with the prompts to use when something breaks.

The project is a habit tracker: name one habit, mark it done today, and see your streak. Small enough to understand. Useful enough to keep.

**New to coding agents?** Start here and follow the steps in order. Already building with Claude Code, Codex or OpenCode? Jump to “For builders” near the end.

*Access and hosting terms checked November 6, 2026. This is a researched guide, not a claim that every account has the same interface or usage allowance.*

## The route at a glance

![Five stages: create a project folder, plan and build with Codex, test in a browser, upload to Netlify, then test the public link.](images/01-folder-to-public-link.png)

*You approve the plan. You test the result. Publishing comes last.*

### Before you start

Have a Windows or Mac computer, an internet connection, a ChatGPT account with Codex access, and a Netlify account on its Free plan. Use normal browser windows when testing whether entries survive reopening. You can test the shared link in a private window separately.

This desktop walkthrough does not cover Linux installation. If you're using Linux, follow the CLI or IDE instructions linked from OpenAI's quickstart. You can still use the same project brief and tests.

## What a coding agent actually does

In an ordinary AI chat, you might ask for some code and get a block of text to copy.

A coding agent can work on the files in a folder you give it. Depending on the tools and permissions available, it can read files, write changes, run checks, and help you investigate errors.

You give it the job. It does the typing. You still decide whether the result does what you asked.

For this project, that means describing a habit tracker, reviewing a short plan, letting Codex create the file, and testing the page in your browser.

You don't need to learn a framework before you start. You do need to keep the project small and notice when the agent adds something you didn't ask for.

## Pick one agent, then stop shopping

For this guide, I would start with **Codex using a ChatGPT account**.

OpenAI's current help page says Codex is included across ChatGPT plans, including Free and Go. The important catch: Codex Cloud is not included with Free or Go. This guide uses a local folder, not a cloud task.

On Windows or macOS, OpenAI documents the ChatGPT desktop app as a way to open a folder and select Codex. There are also CLI and IDE options. The desktop route keeps terminal installation out of this walkthrough.

Use the model available by default in your account. There is no need to choose a benchmark winner to build one HTML page. Availability and defaults can change; the job stays the same.

The other two agents are worth knowing about:

- **Claude Code:** a sensible option if you already have access through an eligible paid Claude plan or API billing. You can use the same project brief. You don't need to buy another subscription to follow this guide.
- **OpenCode:** free, open-source software that lets you choose a model provider. The software being free does not make every model free. It is a good option when you want that choice, but it adds a decision before the first build.

Keep the agent you already have if it can work with local files. The habit tracker is deliberately simple enough that switching tools should not be the main event.

Sources: [OpenAI's Codex access guide](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), [OpenAI's quickstart](https://developers.openai.com/codex/quickstart), [Claude Code plan access](https://support.anthropic.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan), [OpenCode download and FAQ](https://opencode.ai/download).

### Five words you will see

- **Folder:** the place on your computer where the agent can work on this app.
- **HTML:** the page file your browser opens. Here, the styling and behavior live inside it too.
- **localStorage:** a browser's saved data for a particular website origin.
- **Hosting:** a service that makes the app's files available on the web.
- **Deploy:** publish a version of those files to that service.

## 1. Decide what “finished” means

The tracker needs to do a short list of things:

- Let you name one habit.
- Let you mark today complete.
- Count each day once, even if you click twice.
- Show a current streak and a recent-days grid.
- Remember your entries after you refresh the page.
- Work on a phone without sideways scrolling.

That is the whole first version.

No accounts, payments, reminders, AI chat box, leaderboard, database, or connection to another app.

Those additions can wait. Each one creates more things to set up and more ways for the first build to fail.

The storage choice is called **localStorage**: your browser keeps the entries for that website. MDN documents that this storage can persist across browser sessions.

It does not give you a shared account or sync your habit between your phone and laptop. Clearing site data can remove the entries. Private-browsing data is cleared when the private session ends.

That is an acceptable limit for a personal first project. It would be a bad promise for a shared team tracker.

![A hosted app's code reaches a laptop and phone, but each browser keeps its own localStorage. The phone starts without the laptop's entries.](images/02-same-link-separate-data.png)

*The link shares the app. It does not sync your saved habit history.*

Source: [MDN's localStorage documentation](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage).

## 2. Give Codex an empty folder

Create a folder called `habit-tracker` somewhere easy to find.

Open the ChatGPT desktop app, sign in, and follow the current folder-opening setup. Select Codex for software-development work and point it at this folder.

If you are using another supported Codex client, open the same folder there. Don't substitute a cloud task if your plan doesn't include one.

Keep access limited to this project. There is no reason for a habit tracker to read your Downloads folder, private documents, or other repositories.

Leave the normal safety and approval controls in place. If the agent proposes deleting files, changing system settings, or installing a collection of packages, stop and ask why. A one-file browser app should not need those changes.

Before sending the first prompt, check the folder path. An empty project folder is a much better place to learn than the middle of another app.

## 3. Ask for a plan before any code

Paste this prompt:

```text
Build a personal habit tracker in this folder.

Use one file named index.html, with CSS and JavaScript inside it.
Use standard browser features only. No frameworks, external libraries,
external fonts, APIs, accounts, backend, database, or package installs.

The first version should:
- Let me name one habit.
- Have a large "Done today" button.
- Count a calendar day only once, even if I click repeatedly.
- Use my local calendar date, not UTC, to decide what "today" means.
- Show my current streak and a grid of the last 30 days.
- Save the habit and completed dates in localStorage.
- Work on mobile and with a keyboard.
- Show a readable warning if browser storage is unavailable.

Explain how the streak will behave if yesterday is complete but I
haven't completed today yet. Keep that rule consistent in the UI.

Before writing code, explain your plan in 5 short bullets.
Tell me which file you will create, what you will not build,
and how I can check the result. Wait for my approval.
```

These constraints have a purpose. “One file” avoids a build system. “No external libraries” avoids package installation. “Local calendar date” makes the agent think about the difference between your day and a timestamp in another time zone.

The repeat-click rule is especially useful. If you tap the button twice and get a two-day streak, the app is wrong, however nice it looks.

Read the plan. It should describe a local browser app with no sign-up or outside service. If it introduces a database or asks for an API key, reply:

```text
Keep the scope to the requested single-file browser app.
Remove the database, authentication, external services and dependencies.
Revise the plan without writing code yet.
```

Only approve the plan when it matches the app you want.

Anthropic's [Claude Code best-practices guide](https://code.claude.com/docs/en/best-practices) also recommends separating exploration and planning from implementation. The habit is useful whichever agent writes the file.

## 4. Build it, then check the boring parts

Once the plan is right, send:

```text
Implement the approved plan.
Only create or change files inside this project folder.
Keep the app in index.html and don't add dependencies.
When you finish, list what you changed, any checks you actually ran,
and anything you could not verify. Don't call an unrun check a pass.
```

Review any permission requests before approving them. Exact prompts vary by client and settings; don't expect an identical approval screen on every computer.

When the file exists, open `index.html` in your browser. On many systems, you can double-click it.

Treat this as a visual preview first. MDN warns that localStorage behavior for pages opened directly from `file:` URLs is undefined and can vary by browser. If saving fails here, do not immediately conclude that the whole app is broken. Complete the storage check again on the hosted HTTPS page later.

Now try the app:

1. Enter a habit such as “Read one page.”
2. Mark today done.
3. Click the button again. The app must not add another day.
4. Refresh. Check whether your habit and today's entry remain.
5. Make the window narrow. Check that the button and grid still fit.
6. Use Tab to reach the controls and Enter or Space to activate them.

A screenshot proves the page appeared. These checks tell you more about whether it works.

If you cannot test a behavior yet, mark it untested. You do not need to pretend a brand-new tracker has survived a month of use.

## 5. Fix one thing at a time

“Make it better” gives the agent too much room.

Describe what you did, what happened, and what should have happened instead.

For example:

```text
Bug: I clicked "Done today" twice and the streak increased twice.

Expected: one completed local calendar date can count only once.
Fix only this behavior. Keep the design and all other features unchanged.
Explain the cause and give me the exact steps to retest it.
```

Before a bigger edit, make a backup copy of the working folder. Give the copy a name you will recognize, such as `habit-tracker-working`.

If you already know Git, commit the working version instead. The important thing is having a way back that does not depend on the agent remembering what it changed.

Ask the agent to review tricky logic too:

```text
Review the date and streak logic without changing the UI.

Check these cases:
- Today is complete.
- Yesterday is complete but today is not yet complete.
- A day was missed.
- The button is clicked repeatedly on the same day.
- The month or year changes.
- Stored data is missing or invalid.

Explain expected outcomes. Distinguish tests you ran from reasoning only.
Do not add fake completions to my real saved habit.
```

An agent describing a test is not the same as running it. Ask for the evidence, and do the browser checks you can do yourself.

## 6. Put it online with Netlify Drop

For a single-file first app, Netlify Drop removes the repository connection and deployment-command steps.

Netlify's official quickstart says you can drag a project folder into its dashboard and receive a URL ending in `netlify.app`. No Git repository is needed.

The current Free plan has **300 credits per month**, with a hard limit and no automatic recharge. A production deployment currently uses **15 credits**; requests and bandwidth also consume credits. Free does not mean unlimited publishing or unlimited traffic.

Use the Free plan for this exercise. A custom domain is optional and can cost money, so skip buying one.

The steps:

1. Create or sign in to your Netlify account.
2. Check that you're using the Free plan, not a paid trial or upgrade.
3. Open [Netlify Drop](https://app.netlify.com/drop).
4. Drag in the `habit-tracker` folder containing `index.html`.
5. Open the URL Netlify provides.
6. Check the project's public visibility before sharing it.

Netlify documents that visibility depends on your plan and team settings. A project may stay private until you make it public. Being able to view it while signed in does not prove someone else can open it.

For updates, use the existing project's production-deploy drop area. Do not create a new site every time you change a button.

Sources: [Netlify Drop quickstart](https://docs.netlify.com/start/quickstarts/netlify-drop-quickstart/), [Netlify's credit-based plans](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans).

## 7. Test the actual public link

Open the link in a private window to check that it is public. Then open it in a normal browser on your phone and repeat the basic tests.

Expect your phone to start with an empty tracker. That is not a deployment bug. The app stores data in each browser, not in a shared account.

Also expect the hosted site to start without the entries you made in the local file preview. Browser storage belongs to a particular origin. Publishing the file does not upload your locally stored habit history.

On the hosted version, name a habit, mark today done, refresh, and reopen the page. Check that the entry survives in the same normal browser.

Your public URL shares the app's code and interface. It does not automatically share the habits someone enters in their browser. Don't describe this version as a collaborative tracker.

If the site is blank, check that `index.html` is at the top of the uploaded folder. If only you can open it, check visibility. If data disappears after closing a private window, test in a normal window before asking the agent to rewrite storage.

For this project, a successful finish is a public link, a working button, and an entry that survives a refresh. You can stop there.

![Six unchecked tests: click twice, refresh, use a narrow screen, use the keyboard, open signed-out, and try a second device.](images/03-before-you-share.png)

*These are checks to run, not claims that this walkthrough has already passed them.*

## When Codex gets stuck

There are a few failures worth recognizing before you start another long conversation.

**You hit a usage limit.** Check your account's usage display and reset time. Codex Free access is limited; OpenAI does not promise a fixed number of completed projects. A new chat does not reset your allowance. Wait for a reset rather than assuming you need to buy credits.

**The chat keeps compacting without progress.** OpenAI's help page recommends starting a fresh Codex chat with a short summary of the goal and work completed. Save that summary in the project folder first, so you are not relying on your memory either.

**The agent expands the project.** Point it back to the first prompt: one file, no dependencies, no outside services. Ask it to explain why an additional tool is necessary before approving it.

**A change breaks something that worked.** Restore the backup or Git checkpoint, then describe a smaller change. Repeatedly asking the agent to repair its own expanding rewrite can make the damage harder to understand.

**It asks for a key or password.** This app has no feature that needs one. Stop and check the plan. Never paste credentials just because a tool asks confidently.

OpenAI's [Codex access and troubleshooting guide](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) covers the usage and repeated-compaction cases. Starting a fresh chat helps with a stuck conversation, not an exhausted quota.

## For builders: keep the small scope, improve the checks

If you already use coding agents, the useful part of this exercise is the acceptance checklist.

Keep a short `AGENTS.md` in a repository-based version: which files may change, how to run the app, the storage limits, the definition of the streak, and the checks required before a change is finished.

OpenAI documents how [Codex reads AGENTS.md instructions](https://developers.openai.com/codex/guides/agents-md). Instructions help communicate expectations. They are not a substitute for permissions, tests, or reviewing a diff.

For this tracker, I would test date handling before adding another feature. Ask for test cases around local midnight, missed days, month boundaries, duplicate clicks, and invalid stored data. A calendar bug is more important than another animation.

Use a separate test fixture rather than filling the real habit with invented history. Keep a screenshot of the tested version and the exact checks that passed. If a browser check could not run, write that down.

Adding a backend later is a separate project decision. Cross-device sync means accounts, authorization, stored user data, backups, and new failure cases. A local tracker working correctly does not demonstrate that those pieces are safe.

There is a reason to be careful with keys when that day comes. GitGuardian's 2026 report detected **28,649,024 new secrets in public GitHub commits during 2025**. That is a finding from its scanned corpus, not a count of every secret in every repository. The first version here avoids credentials entirely.

Source: [GitGuardian's State of Secrets Sprawl 2026](https://www.gitguardian.com/state-of-secrets-sprawl-report-2026).

## Your next move

Create the folder. Paste the planning prompt. Read what the agent proposes before approving it.

Then get one honest result: a habit marked complete, still there after a refresh, on a link someone else can open.

If a step breaks, reply with three things: **the step number, what you expected, and what happened instead.** Leave account details and passwords out. That is enough information to start fixing the actual problem.
