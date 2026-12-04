  if (isFrame(dir)) { log.push("\nframework + daily 90 (linkedin/FRAMEWORKS.md)");
    const fw = (((brief || "").match(/^Framework[^:\n]*:\s*(\w+)/mi) || [])[1] || "").toLowerCase();
    if (!["charlie", "lara"].includes(fw)) bad('brief.txt has no "Framework: charlie" or "Framework: lara" line', "pick it with linkedin/FRAMEWORKS.md step 1");
    else { ok("framework: " + fw); const max1 = fw === "lara" ? 60 : 55;
      if (l1.length > max1) bad(`line 1 is ${l1.length} characters (${fw}: ${max1} max)`, "cut it to one specific claim");
      if (fw === "charlie" && l2.length > 55) bad(`line 2 is ${l2.length} characters (charlie: 55 max)`, "one promise with a number, ending on a colon");
      if (fw === "charlie" && /^(most people|stop|here|how|the|this)\b/i.test(l1)) bad("line 1 opens with a dead opener (0.77x in Charlie's data)", "open on your claim: a number, a named tool or a stake");
      if (fw === "charlie" && !/:\s*$/.test(l2)) warn("line 2 does not end on a colon (Charlie house hook)");
      if (!/\([^)]{2,30}\)|\b(NEVER|ONE|ALWAYS|EVERY|ONLY|ZERO|NOT)\b/.test(L.slice(0, 3).join(" "))) warn("no (bracket) or CAPS voice mark in lines 1 to 3"); }
    try { const m90 = await import(pathToFileURL(path.join(ROOT, "scripts/li-90.mjs")).href); const s90 = m90.status(folderDate(dir));
      if (s90.locked) bad("90-minute lock: " + s90.why, "do the 90 (15 before, 5 publish, 60 reply + comment, 10 connections), then npm run li:90 -- done --date " + s90.day);
      else ok("90-minute lock: " + s90.why); } catch (e) { bad("90-minute lock not readable: " + e.message, "check scripts/li-90.mjs"); } }

