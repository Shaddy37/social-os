# Start here: 10 jobs Claude can do on your laptop, no coding

Each job is one folder in jobs/ with three things:
- PROMPT.txt: the exact words to paste. A practice version (uses the sample files in practice/) and a version for your real files.
- check.py: a checker that proves the job was done right. Claude runs it for you at the end and fixes anything that fails.
- Sample files to practise on, in practice/.

## 1. Pick your door (both need a paid Claude plan: Pro, Max, Team or Enterprise)

A. Claude desktop app (easiest, no terminal)
1. Download it from claude.com/download and sign in.
2. Use Cowork (or, in the newest app, just ask for a task that needs files) and give it access to this kit's folder when it asks.

B. Claude Code in the terminal (what I use, a little more control)
1. Open Terminal (Mac: Cmd+Space, type Terminal) or PowerShell (Windows: Start, type PowerShell).
2. Install, using the official command from Anthropic's docs:
   Mac or Linux:  curl -fsSL https://claude.ai/install.sh | bash
   Windows PowerShell:  irm https://claude.ai/install.ps1 | iex
3. Close the window, open a new one, type: claude --version  (you should see a version number)
4. Go into this kit's folder: type cd and a space, drag the kit folder into the window, press Enter.
5. Type: claude  and sign in when it asks.

## 2. Check you have Python (the checkers need it)
Ask Claude: "Do I have Python 3? If not, tell me the safest way to install it on my computer." Macs and Linux usually have it. On Windows, Claude will point you to python.org or the Microsoft Store.

## 3. Do one practice job
Open jobs/01-photos-by-date/PROMPT.txt, copy the PRACTICE block, paste it into Claude, and watch. It will show you a plan, wait for you to type go, do the job, then run the check. You want to see: RESULT: all 9 checks passed.

## 4. Do it on your real files
Use the second block in the same PROMPT.txt. Replace every [bracket] with your own folder or file. Tip: you can drag a folder into the terminal window to paste its path.

## Rules that keep you safe (they are in CLAUDE.md, so Claude follows them too)
- Your originals are never deleted, moved or edited. Every job writes a new copy.
- Claude shows a plan and examples before touching more than 20 files.
- Nothing is invented. Every number and quote is checked against your files.
- Practise first. The practice files are fake, so a mistake costs nothing.

## The 10 jobs
01 Rename and sort photos by the date they were taken
02 Clean up a messy Downloads folder and find true duplicates
03 Fix a messy contact list (duplicates, names, phones, dates)
04 Merge bank and card statements into one budget that adds up to the cent
05 Turn a folder of invoice PDFs into one spreadsheet
06 Summarise a stack of PDFs, with quotes you can check
07 Turn a meeting transcript into decisions and a to-do list
08 Shrink phone photos for email or a website (and remove your location)
09 Make a personalised PDF for every row of a spreadsheet
10 Turn your CV into a one-page personal website

## If a check fails
Copy the whole check report, paste it back to Claude, and say: Fix every FAIL, then run the check again.
That is the whole trick. The checker is strict on purpose, so you do not have to be.
