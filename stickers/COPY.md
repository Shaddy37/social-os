# Comment copy that goes with the stickers

Rotate. Never the same line or the same image two posts in a row. Plain text, paste as is.

## C2, about 45 minutes: the repost ask (attach a repost-N image)
1. If this was useful 💙 #Repost it. More AI builds, prompts and real use cases coming.
2. Saving this? A repost puts it in front of one more builder ♻️
3. Know someone shipping with agents this week? Repost this for them ♻️
4. One tap on repost and this lands in front of your team ♻️

## Comment trigger posts (C1 = trigger, C2 = repost)
Only when the thing you promise is ready to send BEFORE the post goes live.
1. Put the trigger in post.json: "trigger": {"word": "GUIDE", "gives": "my Claude Code setup guide", "link": "https://..."}
2. npm run sticker -- --post posts/<folder>   makes out/trigger.jpg with that word, and out/repost.jpg
3. Last line of the post body: Want my Claude Code setup guide? Comment GUIDE and I'll DM it to you.
4. C1, right after posting, attach out/trigger.jpg:
   Comment GUIDE below 👇 and I'll DM you my Claude Code setup guide. Connect with me first so the DM lands.
5. C2, about 45 minutes, attach out/repost.jpg: a repost line from above.
6. DM every commenter (rotate the wording so it never looks automated):
   - Hey [name], here's the guide you asked for: [link]. If it helps, a repost puts it in front of one more builder ♻️
   - Hey [name], as promised: [link]. Tell me what you build with it.
   - Hey [name], here you go: [link]. Questions? Reply here, I read every one.

One-off image with any word: npm run sticker -- comment-1 --keyword GUIDE

## C3, about 3 hours: bonus fact + follow (attach follow-1)
- Bonus: [one fact that did not fit, number in facts.json].
  If this was useful 💙 #Repost it, and follow me for more real AI builds: the system, the prompts, and what broke.

## Nov 21 (Shadab): LinkedIn C1 = Substack CTA (https://shadabdoai.substack.com). C2 = repost ask + repost-N sticker (last used: repost-3, Nov 21).
