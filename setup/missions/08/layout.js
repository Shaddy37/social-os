  { // Shadab, Nov 5: never the same layout 2 posts in a row (templates too, not only worlds)
    const me = path.basename(path.resolve(dir)); if (/^\d{4}-\d{2}-\d{2}-/.test(me)) {
      const usedBy = d => { const pj = readJSON(P("posts", d, "post.json"), {}) || {}; if (pj.spare) return null;
        const used = pj.picked ? [String(pj.picked)] : fs.readdirSync(P("posts", d)).filter(f => f.endsWith(".json") && !["facts.json", "post.json"].includes(f)).map(f => (readJSON(P("posts", d, f), {}) || {}).world).filter(Boolean);
        return used.length ? { d, used } : null; };
      const prev = fs.readdirSync(P("posts")).filter(d => /^\d{4}-\d{2}-\d{2}-/.test(d) && d < me).sort().reverse().map(usedBy).find(Boolean);
      const mine = PICK ? [PICK] : slots.map(x => x.world); const same = prev ? mine.filter(w => prev.used.includes(w)) : [];
      if (same.length) bad(`same layout as the post before (${prev.d}): ${same.join(", ")}`, "Shadab's rule: never the same layout 2 posts in a row. Pick another template or world in design.md");
      else ok(prev ? `layout differs from the post before (${prev.d})` : "layout: no earlier post to compare"); } }
