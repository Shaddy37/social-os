# instagram/library: every approved Instagram image (Nov 5 to 6, 2026)

Shadab: "these are greats for now keep making me like this and push all things to os with images too".
The images arrive through the brain robot (task `fetch-library`, scripts/fetch-library.sh), because Brain can only push
text to GitHub. Rules for using them: instagram/PLAYBOOK.md. Captions: instagram/CAPTIONS.md.
Where we stopped: instagram/HANDOFF-2026-11-06.md. Before making anything new: instagram/USED.md (no repeats).

## profile/
- profile-cartoon.png: his cartoon on the brand gradient (the OLD profile picture; now only his comic character)
- profile-sticker.png: his real photo as a white-bordered sticker on the gradient (his profile picture on every social since Nov 6, and the headshot on every new brand slide)

## posts/ (singles + carousel 1)
| day | file | family | made from (source/) |
|---|---|---|---|
| 1 | day-01-claude-limit.png | picture sum | igv/p1.html |
| 2 | day-02-comic-2023-2026.png | same guy, 3 years | igv/comic.html + comic-final.png |
| 3 | day-03-claude-code-commands.png | teaching list with objects | ig3/c.html |
| 4 | day-04-chai-chart.png | chart joke | ig3/a.html |
| 5 | day-05-pull-requests.png | UI mockup, then vs now | ig3/d.html |
| 6 | day-06-dev-combo.png | pick your combo | ig3/b.html |
| 7 | day-07-agent-tier-list.png | tier list | ig3/e.html |
| 8 | day-08-quick-fix-comic.png | comic story | the comic art ig3/g.png, fitted to 1080x1350 |
| 9 | day-09-chatbots-terminal.png | rival swap (RETIRED, never post) | ig3/f.html |
| 10 | day-10-carousel-agents-by-stars/slide-1 to slide-6 | ranked tool carousel | car/s1-cover.html to car/s6-last.html |
| 11 | day-11-power-goes-out.png | normal people vs me | ig5/p1.html |
| 12 | day-12-heart-rate.png | chart joke | ig5/p2.html |
| 13 | day-13-builder-maxxing.png | object collage + black bar | ig5/p3.html |
| 14 | day-14-family-wedding.png | chat bubbles | ig6/p13.html |
| 15 | day-15-energy-givers-takers.png | givers vs takers | ig6/p14.html |
| 16 | day-16-expectation-vs-reality.png | expectation vs reality | ig6/p15.html |
| 17 | day-17-dev-history.png | timeline | ig6/p16.html |
| 18 | day-18-mom-was-right.png | what X thinks I do | ig6/p17.html |

## carousels/ (all slides in order, in ONE post)
| folder | slides | shape | made from (source/) | status |
|---|---|---|---|---|
| 02-meanwhile-me/ | 6 | cover = the whole list as objects, then one object a slide | car2/s1.html to s6.html | approved Nov 6 |
| 03-agent-habits/ | 3 | panorama (one 2160x1350 picture cut in half) + brand slide | car3/pano.html + end.html | approved Nov 6 |
| 04-5-tools/ | 7 | tool list with real homepage screenshots, photo cover with the Apple logo on the lid | car4/s1.html to s7.html | posted Nov 6 |
| 05-shipping-solo/ | 7 | cover = all 5 truths as real-looking UI cards, then one truth a slide (card, headline, 3 bullets) | car5/s1.html to s7.html | v2 (no repeats), waiting for his OK |
| 06-one-more-prompt/ | 6 | same template, swap one thing: the clock time and the UI card change, the headline stays | car6/s1.html to s6.html | v2 (no repeats), waiting for his OK |
| 07-free-claude-courses/ | 7 | course list with real Claude Academy page screenshots, one course a slide | car7/s1.html to s7.html | he said "cert are looking great" |
Captions: carousels/CAPTIONS.txt and instagram/CAPTIONS.md. Folders 05, 06 and 07 also hold ig-cXX-*.txt (caption) and
ig-cXX-*-ALT-TEXT.txt (alt text, one line a slide), blank lines carry U+2800. carousels/captions-05-06-07.json has both as data.

## source/
The real render files: HTML + base.css + logos (svg) + photo props (props/*.png) + shot.mjs (Playwright screenshot at
1080x1350). base.css loads Inter Tight, Inter and JetBrains Mono from Brain's machine (`file:///opt/sd-google-fonts/...`)
and shot.mjs has Brain's paths: on another computer, point both at local copies of the same Google fonts.
Props are AI-made photo objects (Brain), never logos. Logos are the real files. A prop that is already in a post is used
up (instagram/USED.md): never reuse it.
car2, car3, car4 = the Nov 6 carousels: base.css has the `.gr` gradient class (and `.grl`, the light one for dark
photo covers), head.png = the OLD cartoon headshot, car4/shots = the real homepage screenshots taken Nov 6 (the -c
files are the crops used), car4/cover-photo.png = the AI photo cover made by Brain.
car5, car6, car7 = carousels 05 to 07 (Nov 6): head.png = his sticker photo headshot (profile-sticker.png cropped
152,70 to 872,790, saved at 600px, shown round). ui2.css = the UI cards (domain search, browser tabs + 16x16 favicon,
Chrome DNS error page, privacy policy doc, support email, dark terminal, music player, sunrise widget), built in HTML:
the names (yourapp, Jake) and numbers are a joke, not his real data. ui.css in car5 is the retired first version.
car7/shots = Claude Academy course page screenshots taken Nov 6 in a fresh browser (the -c files are 1264x720 crops),
car7/tpl.html = the one-course slide template.
