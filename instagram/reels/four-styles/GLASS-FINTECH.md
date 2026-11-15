# Glass Fintech (code GLASS)

Gold: reel 49, `library/2026-11-14/r49_thinking_bill/` (index.html is the source of truth for timings and easing).
It is a style, not a template: reuse the language below, build new scenes for every topic.

## What it feels like
A premium fintech app ad. Near-black with a purple glow, frosted glass cards, a cursor that clicks things, and smooth 3D flips into a warm cream world for the numbers.

## Best topics
Money and pricing, "the hidden cost", plans and tiers, settings people never touch, API bills, limits, usage, anything with a switch, a slider or a receipt.

## Canvas, type, color
- Dark world: #07060c with a radial purple glow, frosted glass (backdrop blur, thin white border, inner highlight).
- Cream world: `cream.jpg`, Playfair Display caps captions, dotted grids, white receipts with a torn edge, diagonal gradient slashes, blurred floating logos.
- Type: DM Sans 600 white lines + Instrument Serif italic gradient punch lines (two lines per scene, the second one is the payoff), JetBrains Mono for numbers in code and labels.
- Real assets: real docs or pricing screenshots in white cards with a gradient marker sweeping the exact line that is spoken.

## Motion grammar (the signature moves)
1. **Glass card rise**: a frosted UI card rises with a slight scale and blur, already moving on frame 0.
2. **Floating tags**: small values (+$0.02) float up out of the card and fade.
3. **Pocket cards**: plan cards lift out of a glass pocket one by one, the important one glows hot.
4. **Cursor click**: a 3D cursor flies in, presses (scale down and back), a ripple ring expands.
5. **Y-flip**: the whole scene turns 90 degrees on Y into the cream world, and back again.
6. **Bars on a dot grid**: bars shoot up with counters, a tilted gradient stamp lands ("5x").
7. **Receipt**: a receipt slides up with rows appearing, one row highlighted with a gradient band.
8. **Toggle shake**: a switch that refuses: the cursor clicks, it shakes, the label turns red.
9. **Slider drag**: a segmented control with a DEFAULT tag, the cursor drags the knob to the better setting.
10. **Docs card**: a real screenshot slides up from the bottom, marker sweeps on the spoken words.
11. **Follow pill**: CTA with a glass square photo and a Follow pill that the cursor turns into Following.

Pick the moves the topic needs, change the order, and invent at least one new move per reel.

## Hook rules in this style
Frame 0 shows the glass card with something already happening (tags floating, a counter running). The money line or the hidden-thing line is said in the first 3 s, the source (docs, pricing page) appears by 5 s.

## Sound
Lo-fi hip-hop bed (gold used b4_hiphopcalm), soft pops on cards, clicks on every cursor press, a buzz on the refusing toggle, ticks while the slider moves, a boom on each flip.

## Do not
Do not reuse the r49 props (the hidden-thinking response card, +$0.02 tags, $4 / $20 plan cards, the 5x bars, the same-rate receipt, the thinking toggle, the effort slider): they are in USED.md. Never invent prices: every number comes from a real page that is shown on screen.
