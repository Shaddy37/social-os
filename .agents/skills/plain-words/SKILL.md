---
name: plain-words
description: The 5-second stranger test for Shadab's linkedin-os. Use it in /idea to test a topic, in /hooks on every hook and title, and in /caption on LinkedIn, X and Facebook before npm run check. Use it any time a draft has tech words, or a topic only developers would care about.
---

# plain-words: anyone in the world gets it in 5 seconds

Shadab, Nov 4: "choose one of the best topics, but simple topics that can be understood by any person in the world.
Some topics will be complex, so you will have to understand them and explain them too." (brand/REJECTED.md 15)

## The stranger

A smart founder who has never opened a terminal. A student in Lahore. A shop owner scrolling Facebook. Busy, curious,
zero tech words.

## The test (a topic, hook or headline passes only with 3 yes)

1. **Every word known?** Nothing from `brand/rules.json` plain_words (tokens, API, latency, parameter, endpoint,
   inference, context window...). Product names people know are fine: ChatGPT, Claude, Google, Anthropic, OpenAI.
2. **Why it matters to THEM, in one line?** Money, time, a free thing, a ban, a risk, a famous name, a habit they have.
3. **Could they repeat it to a friend?** Say it out loud as one sentence. If you stumble, it fails.

## In /idea

Score the "simple" row: 2 = passes as is. 1 = technical, but you can say what changes for a normal person in one
plain line (write that line). 0 = needs tech knowledge to care: DROP the topic and take the next one. Never keep a
0 topic because it is new or because the numbers are good.

## The rewrite recipe (hooks, headlines, the top of every caption)

1. Lead with what a person feels: faster, cheaper, free, banned, safer, gone, bigger.
2. Name the famous company or person.
3. Use a number people already understand: $, %, minutes, a count. Every number still needs facts.json.
4. Use an everyday picture for the tech part: "like re-reading the whole book every time you turn a page".
5. The tech detail goes lower down, explained, or it goes.

## Examples

| fails | why | passes |
|---|---|---|
| "Anthropic just cut long Claude Code waits by 35%. The wait for the first word, at 500k to 1M tokens." | tokens, first word: a stranger has no idea why to care. Shadab: "what is this resending" | drop the topic in /idea (it scored 0 on simple) |
| "What Claude Code Stopped Resending" | resending: an API detail, not a reason to care | a different topic |
| "Anthropic just dropped 13 free AI courses. All certified." (his post, 72,043) | | free, a famous name, a count |
| "Stop paying $200/mo for 6 different AI subscriptions." (his post, 6,918) | | money everyone understands |
| "Most people open Claude Code and start typing. That is the mistake." (his post, 14,222) | | a habit and a promise of the fix |

## Output

For a topic: the score (0, 1 or 2) and the one plain line. For a caption: the changed lines, before and after.
Change words only. Never change a number, a name, a link or a fact.
