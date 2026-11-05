# The SAFE gift: what dm.mjs pastes into the DM (this title line is skipped)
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
