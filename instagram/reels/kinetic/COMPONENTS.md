# Kinetic components: what is already built, and which reel to copy it from

Read this after the beat sheet (START-HERE step 3) and before writing any new card. Copy the CSS class from the reel's
`reel.html` / `extra.css` and the motion from its `reel.js` `scenes(t)`. Helpers (`add`, `setT`, `cardV`, `popV`, `labV`,
`prog`, `eo3`, `fmt`) live in `core_a.js`.

## Screens and devices
| piece | what it does | copy from |
|---|---|---|
| TV frame `.tv` (920 px), `.tvm` mini (420), `.tve` end card (700) | black bezel + screen; stack several `<img>` layers inside `.sc` and switch them with opacity or clip-path | `library/2026-11-10/cleantv_kinetic` |
| Before / after wipe | `clip-path: inset(0 X% 0 0)` on the after image + a white handle `.hd` that moves with it (1.25 s, ease in-out) | cleantv_kinetic (11.75 s) |
| Highlight box on a screenshot `.hb` (red) / `.hb.g` (green) | placed in % of the screen, fades in on the spoken word | cleantv_kinetic (sponsored ad, Netflix tile) |
| Demo GIF played frame by frame | GIF frames saved as JPGs, shown by time (`DFR`) inside a terminal card | `caveman_kinetic` |

## Terminals and settings
| piece | what it does | copy from |
|---|---|---|
| Dark terminal `.term` + `typ(id, text, t, start, seconds)` | types a command with a blinking block cursor; lines `.d` grey output, `.ok` green | cleantv_kinetic |
| Live counter inside a line | `switched off: N / 25 apps` counting up with ticks in the mix | cleantv_kinetic |
| Light terminal with slash commands | typing `/review`, `/qa`, `/ship` | `2026-11-08/gstack_kinetic` |
| Settings list `.set` + tap counter `.tap` + ripple `.rp` | breadcrumb header, a row tapped 7 times (Build), a toast after | cleantv_kinetic |
| Toggle switch `.sw` + `sw(id, p)` | slides on (green) or off (grey) on the spoken word | cleantv_kinetic (USB debugging on, then off) |
| Permission modes card `.cc` + Shift + Tab keycaps `.kc` | rows light up one by one | `harness_kinetic` |

## Proof cards
| piece | what it does | copy from |
|---|---|---|
| Repo card `.repo` | real banner, owner avatar (GitHub id checked), stars + forks counting up | cleantv_kinetic, gstack_kinetic, caveman_kinetic |
| Badge image card `.trd` | the project's own badge image (Trendshift #1) | cleantv_kinetic |
| Quote card `.qt` | verified avatar + the person's exact words + where they said it | cleantv_kinetic |
| Docs quote `.dq` | docs URL header + the quote with one highlighted phrase | harness_kinetic |
| Paper card `.pp`, bar chart `.bars`, study figure `.fg` | arXiv id, title, authors, counters; bars filling; the paper's own figure | harness_kinetic |
| Blog post card with counters | the vendor's real title, date, authors | `cloudflare_audit_kinetic` |
| Stat tiles `.st` | 3 gradient numbers counting up | cleantv_kinetic |
| Press strip `.fi` | a crop of the project's own "featured in" image | cleantv_kinetic |
| Checklist `.ck` / `.ckr` | rows tick green one by one | cleantv_kinetic, harness_kinetic |
| Supported / not supported chips `.chip.g` / `.chip.r` | what works and what does not, before the how-to ends | cleantv_kinetic |

## Diagrams
| piece | what it does | copy from |
|---|---|---|
| Device to device link | logo card, dashed line, Wi-Fi icon, a dot travelling along, a label pill (ADB) | cleantv_kinetic |
| Hub with 4 cards, agentic loop ring with an orbiting dot | | harness_kinetic |
| Role cards flipping to commands, contribution graphs | | gstack_kinetic |

## Rules these pieces taught us
- Never crossfade two screenshots that both carry text (Nov 9: "Netflix" and "Prime Video" blended on the end card). Cut, wipe or slide.
- Crop the screen only, never the bezel or the frame around a photo. Keep the source's aspect ratio.
- Every asset gets a `.src` line (22 px) or its source inside the card. Real screenshots are never blurred or retouched.
- A how-to reel ends with what does NOT work and the safety step (switch debugging off), then the CTA.
- Cards over 920 px wide or images wider than their card fail the judge (CLIP): use `width: 100%` for images inside padded cards.

## Motion library (`motion.js` + `motion.css`, Nov 9)
Loaded by the template. Build with `M.<piece>()` inside `add()`, drive it in `scenes(t)`. All 13 in one reel: `library/2026-11-10/motion_demo/`. Never give a piece the id st, grid, wm, L or cap.
| piece | build | drive | use it for |
|---|---|---|---|
| Cursor | `M.cursor()` (add it last) | `M.cursorTo(el,t,[[t,x,y,click?]],[show,hide])` | clicking the real button in a screenshot |
| Browser scroll-zoom | `M.browser(id,src,url,w,h)` | `M.scrollZoom(id,t,[[t,scrollY,zoom,fx,fy]])` | a README, docs or pricing page, zoom on the line that matters |
| Self-drawing chart + crash | `M.chart(id,pts,w,h,crashFrom)` | `M.drawChart(id,t,a,d,crashAt)` | price drops, benchmark falls, real data only |
| Code diff | `M.diff(id,file,[[+/-/' ',text]])` | `M.diffReveal(id,t,a,step)` | what an agent changed, config files |
| Chat / social stack | `M.chat(id,msgs)` | `M.chatReveal(id,t,times)` | asked vs did, reactions, report agents |
| Split-flap number | `M.flap(id,cells)` | `M.flapTo(id,'84,956',t,a,d)` | stars, prices, dates |
| Drop + stack | any card | `M.dropAt(el,t,a,x,y)` | cost piling up, limits, files |
| Race bars + crown | `M.race(id,title,rows)` | `M.raceRun(id,t,a,d,rows)` | model or tool comparisons with real numbers |
| Swarm | `M.swarm(id,n,w,h,seed)` | `M.swarmStep(id,t,a,d,link,pulse,gather)` | agents, crowds, networks; a great hook (alive on frame 0) |
| Marker sweep / strike | `M.mark(id,html,'under'|'strike')` | `M.sweep(id,t,a)` | the key phrase, killing a myth |
| Pings | `M.pings(id,[[x,y]])` | `M.pingRun(id,t,times)` | countries, users, servers |
| Meter | `M.meter(id,label)` | `M.meterTo(id,t,[[t,v]])` | tokens, credits, battery, limits |
| Steps rail | `M.steps(id,items)` | `M.stepsRun(id,t,times)` | how-tos, workflows |
| Punch word | in CAPS write `~word` | automatic | the one word per line that carries the feeling |
