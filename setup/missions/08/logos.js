    { const PD = post.date || path.basename(path.resolve(dir)).slice(0, 10); if (/^\d{4}-\d{2}-\d{2}$/.test(PD) && PD >= "2026-11-05") { // Shadab, Nov 5: logos are "a rule that you have to follow again and again"
      const cardLogos = []; JSON.stringify({ ...S, deco: undefined }, (k, v) => { if ((k === "logo" || k === "mascot") && v) cardLogos.push(v); return v; });
      if (cardLogos.length < 2) bad(`logo rule: ${cardLogos.length} real logo on the cards (need 2 or more)`, 'add "logo": "<file>.svg" to the cards that name a tool or company (brand/assets/logos, or npm run logos -- <name>)');
      else ok(`logo rule: ${cardLogos.length} real logos on the cards`);
      const tplFile = isRef(x.world) ? P("references/templates", x.world + ".html") : P("worlds", x.world + ".html");
      const hasDeco = fs.existsSync(tplFile) && fs.readFileSync(tplFile, "utf8").includes("S.deco"); const D = Array.isArray(S.deco) ? S.deco : [];
      if (!hasDeco) warn(`logo rule: ${x.world} has no background logo layer yet (big faded logos). Add one when it is rebuilt`);
      else if (D.length < 2 || D.length > 4) bad(`logo rule: ${D.length} background logos (need 2 to 4)`, 'add 2 to 4 "deco" logos: big (300 to 520 px), faded, partly off the edge, the main company of the post first');
      else if (D.some(d => !(d.o >= 0.04 && d.o <= 0.18))) bad("logo rule: a background logo is too strong or invisible", "keep every deco opacity between 0.05 and 0.16");
      else ok(`logo rule: ${D.length} background logos`); } }
