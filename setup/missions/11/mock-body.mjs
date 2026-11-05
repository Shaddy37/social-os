// Mission 11 test double: the Mission 09 fake Apify, plus it keeps the body of the run request (MOCK_BODY) so the proofs can read the actor input.
import fs from "fs"; import "../09/mock-apify.mjs";
const f0 = globalThis.fetch;
globalThis.fetch = async (u, o = {}) => { if ((o.method || "GET") === "POST" && process.env.MOCK_BODY) fs.writeFileSync(process.env.MOCK_BODY, String(o.body || "")); return f0(u, o); };
