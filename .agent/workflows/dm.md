---
description: Someone commented, viewed, connected or messaged. Shadab tells you in plain words, you hand him the DM to paste. He never remembers who got what: the OS does.
---

# /dm: the DM desk

Shadab talks normally. You turn it into one line, run it, and paste the COPY THIS block back to him in chat.
You never send anything (AGENTS law 12). Read `brand/DMS.json` (the rules) and `brand/POSITIONING.md` (what he sells, and what he never says) once per session.

## What he says, what you run

| Shadab says | you run |
|---|---|
| "Ali Khan commented BUILD" | `npm run dm -- BUILD "Ali Khan"` (any trigger word in CAPITALS works) |
| "Ali, Sara and Omar commented BUILD" | `npm run dm -- BUILD "Ali Khan" "Sara Malik" "Omar Farooq"` (each gets a different version) |
| a screenshot of comments | read every name and word, then one line per word as above. Ask if a name is unreadable |
| "Ali left a nice comment about rule 3" | `npm run dm -- comment "Ali Khan" --about "rule 3"` (add `--post posts/<folder>` when you know the post) |
| "Ali viewed my profile" | `npm run dm -- viewer "Ali Khan"` |
| "Ali connected" / "accepted my request" | `npm run dm -- connect "Ali Khan"` |
| "Ali wants me to build something" / "asked my price" | `npm run dm -- hire "Ali Khan"` |
| "Ali told me what he's building" / "send Ali the form" | `npm run dm -- apply "Ali Khan"` (the Work With Me form: SaaS build or AI consultancy) |
| "Ali asked about ApePublish" | `npm run dm -- waitlist "Ali Khan"` |
| "Ali wants more" / "where can I learn this" | `npm run dm -- newsletter "Ali Khan"` |
| "Ali replied: ..." (or a screenshot of the chat) | `npm run dm -- replied "Ali Khan" "<their words>"`, then write ONE reply yourself (below) |
| "Ali didn't reply" | `npm run dm -- followup "Ali Khan"` |
| "who do I message today?" | `npm run dm -- due` |
| "what did I send Ali?" | `npm run dm -- who "Ali"` |
| "I didn't send that one" | `npm run dm -- undo` |
| "Ali commented again" (and already has an unanswered DM) | the script prints STOP and logs it as seen. Tell Shadab: no DM needed |

## Rules you never break

1. Paste the COPY THIS block exactly. Change nothing unless Shadab asks.
2. FAIL or STOP lines: tell Shadab in one plain sentence what it means and what you need (a post, a link, a name).
3. Never a price, an offer or a link in a first message, unless they asked for the thing (trigger, waitlist, newsletter). The script already does this: do not "improve" it.
4. A reply (they wrote back) is the only DM you write by hand: 2 to 5 short lines, Shadab's voice (`brand/VOICE.md`), answer their question first, then one question back. If they described a real project, send the form: `npm run dm -- apply "<name>"` (offers: `brand/POSITIONING.md`). If AI is the wrong tool for it, say so straight. Show it, then log it: `npm run dm -- log "<name>" --situation reply`.
5. Over 20 DMs today? The script warns. Tell Shadab to send the rest tomorrow, except people who asked for something.
6. No newsletter link yet? The script refuses newsletter DMs. Ask Shadab for his Substack link and put it in `brand/DMS.json` → `links.newsletter`.
7. A new trigger word for a post: `"trigger": {"word": "WORD", "gives": "<what they get>", "file": "gift.md"}` in that post's `post.json`, plus `gift.md` (plain text, the first `#` line is skipped). Or `"link"` instead of `"file"` when the thing lives online.

## End of every /dm

One line to Shadab: how many DMs today (the TODAY line) and anyone due tomorrow (`npm run dm -- due`).
