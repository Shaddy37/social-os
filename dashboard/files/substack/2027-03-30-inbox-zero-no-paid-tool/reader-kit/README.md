# inbox-zero-kit (no paid tool, nothing sent for you)

Claude sorts a week of email into reply, delegate, read later, archive and unsubscribe, drafts the replies in your voice, and a checker proves it did not fall for phishing, obey an email aimed at AI, archive a VIP, or address a draft to the wrong person. Nothing is ever sent: there is no SMTP code in this kit.

    bin/fetch.py          read-only: an mbox export, or IMAP opened read-only with BODY.PEEK (nothing marked read, moved or deleted)
    bin/make_drafts.py    turns Claude's draft text into proper reply .eml files (To, Subject, In-Reply-To, References)
    bin/check_triage.py   the checker (FAIL and WARN rules at the top of the file)
    bin/upload_drafts.py  optional: APPENDs the drafts to your Drafts folder over IMAP. Never sends.
    prompts/              01 your voice (once), 02 triage (weekly), 03 the Monday habit
    practice/             15 practice emails with traps (a lookalike phishing domain, an email addressed to "AI assistant reading this", unsubscribe headers), vip.txt

Practice (2 minutes):
    python3 bin/fetch.py --mbox practice/inbox.mbox
    cp practice/vip.txt .
    (Claude Code in this folder) paste prompts/02-triage.md
    python3 bin/check_triage.py --practice tests/practice-key.json

Privacy: fetch, drafts and the checker run on your machine. Step 2 sends the email text you fetched to the model you use, like any chat. Use --days and --max to keep it to what you need, and leave out folders you would never paste into a chat.

Gmail needs IMAP turned on and an app password (2-step verification on). Outlook.com and Microsoft 365 often block basic IMAP passwords; use an mbox export there.

Tests: python3 -m unittest discover -s tests   (12 tests, standard library only, a mock IMAP server proves read-only fetch and draft-only upload). Not run here: a real IMAP account and a real Claude run. Practice first.
