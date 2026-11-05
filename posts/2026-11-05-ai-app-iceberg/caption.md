## LinkedIn
7,403 AI-built apps left their customers' data open this week.
No hacker needed. Just a browser.
The apps looked fine. The problem sat under the water.

Researchers scanned 159,041 apps built with Lovable.
On 7,403 of them, anyone could read customer emails without logging in.
Some showed passport numbers. One forum showed 200,000+ private messages.

Nobody broke in.
The database rules were never switched on.

That's the AI app iceberg 👇

✦ Above the water: what people see
↳ The prompt, the demo, the login page, the launch post

✦ Under the water: what keeps data safe
↳ Database rules on every table (Supabase calls it RLS)
↳ New tables start locked, not open
↳ The logged-out test: open your app in incognito and try to read data
↳ Keys in secrets, the master key never in the browser

✦ The deep: what keeps it shipping
↳ My agents read freely, every write waits for my yes
↳ A second agent reviews every change
↳ Nothing goes live on a red test

This morning my agent checked ApePublish's database.
47 tables. 47 locked.
One read-only check. Nothing changed.

The prompt builds the tip.
You still have to build what's under it.

Save this for your next build.
Want all 12 checks as a list you can run today? Comment SAFE and I'll send it.

P.S. When did you last open your own app logged out?

## Comments
C1 (right after posting, attach out/trigger.jpg): Comment SAFE below 👇 and I'll DM you the 12 checks I run before an AI-built app goes live. Connect with me first so the DM lands.

The full story, if you want it:
Cybernews, what the researchers found: https://cybernews.com/security/lovable-ai-apps-expose-personal-information/
Sifted, the original report: https://sifted.eu/articles/lovable-apps-expose-sensitive-user-data-researchers-find
Supabase, how database rules work: https://supabase.com/docs/guides/database/postgres/row-level-security

C2 (about 45 minutes, attach out/repost.jpg): Know a founder shipping an AI-built app this month? Repost this for them ♻️

C3 (optional, about 3 hours, attach stickers/out/follow-1.jpg): Bonus: this isn't only Lovable. UpGuard looked at about 300,000 sites running on Supabase and found 16,326 databases with tables anyone could read. Follow me for more real AI builds: the system, the prompts, and what broke.

## X post
7,403 apps built with lovable left customer data readable with no login. nobody hacked them, the database rules were off.

my agent checked apepublish this morning: 47 of 47 tables locked. open yours in incognito today.

cybernews.com/security/lovable-ai-apps-expose-personal-information/

## DM
(npm run dm -- SAFE "<their name>" writes this with their name, rotates the wording and logs it. This is version 1.)

Hey [name], thanks for the SAFE 🙌

Here it is, the 12 checks I run before an AI-built app goes live:

Works for any app on Supabase: Lovable, Bolt, Replit, Cursor or Claude Code builds.

1. Database rules on. In Supabase, any table marked "Unrestricted" is open to everyone. Turn RLS on for it.
2. Locked by default. A table with RLS on and no rule is closed to everyone. Open it on purpose, one rule at a time.
3. The logged-out test. Open your app in an incognito window and try every page that shows customer data. You should see nothing.
4. Keys in secrets. API keys live in your host's secrets (GitHub secrets, Vercel or Cloudflare settings). Never in the code, never pasted in a chat.
5. Master key stays home. The service_role (secret) key only runs on your server. If it is in your frontend code, change it today.
6. Own rows only. A good rule checks the user: auth.uid() = user_id. A rule that just says "true" lets everyone in.
7. Check every request. Your server checks who is calling before it reads or writes anything.
8. Collect less. Don't ask for passports, IDs or card numbers you don't need. Data you never collect can't leak.
9. Rate limits. Cap how often one visitor can hit your API. Start with login and sign up.
10. Check every input. Check what forms send on the server, not only in the browser.
11. Verify payment calls. Check the webhook signature from your payment provider before you mark anything paid.
12. Test a restore. Restore one backup into a test project. A backup you never restored is a guess.

Fastest start: in your Supabase dashboard, open Advisors, then Security Advisor. Fix every red line it shows.

Quick question: what are you building with AI right now?
