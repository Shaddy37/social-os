# Make it a habit

Monday, 15 minutes:
1. python3 bin/fetch.py --imap <host> --user <you> --days 7
2. Paste prompts/02-triage.md into Claude Code in this folder.
3. Read the warnings first (numbers in drafts), then the reply drafts. Edit any [CHECK: ...].
4. Either open the .eml files, or python3 bin/upload_drafts.py --imap <host> --user <you> --folder "[Gmail]/Drafts" and send from your mail app yourself.
5. Do the archive and unsubscribe buckets by hand in your mail app (search the subjects from triage.csv). The kit never changes your mailbox for you.
