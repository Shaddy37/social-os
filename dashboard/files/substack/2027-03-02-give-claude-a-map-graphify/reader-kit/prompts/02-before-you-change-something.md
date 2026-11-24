# Before you change a shared file (with the graph built)

---
I want to change <file or function>. Before touching anything, use the graphify graph to list every file that depends on it directly or through other files, and the shortest path from <entry point> to it. Mark each link as EXTRACTED or INFERRED as graphify reports it. Then check the 3 riskiest callers in the code itself and tell me what would break. Do not edit yet.
---

Why the second half matters: INFERRED edges are graphify's resolution, not a line in your code. The agent should open the file before it trusts one.
