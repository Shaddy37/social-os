exec(open('/home/user/work/shs/shs.py').read()); exec(open('/home/user/work/shs/covers.py').read()); exec(open('/home/user/work/shs/hero2.py').read()); exec(open('/home/user/work/shs/hero3.py').read()); exec(open('/home/user/work/shs/hero4.py').read()); exec(open('/home/user/work/shs/hero5.py').read())
ALL={}; N=5
def C5(key,*P): ALL[key]=emit(key,list(P))
# G1 Dec 26 backend
C5('G1',hero_schema(N,'FREE · OPEN SOURCE','4 free backends','instead of Firebase',[('appwrite','Appwrite'),('parse-community','Parse'),('InsForge','InsForge'),('nhost','Nhost')],'backends live'),
 rank_slide(2,N,'BACKEND IN A BOX','purple','Skip the backend work','auth, database, storage.',[
 ('appwrite','Appwrite','ALL-IN-ONE','Auth, databases, storage, functions, hosting.',58559),('parse-community','Parse Server','NODE.JS','A proven backend for apps.',21398),
 ('InsForge','InsForge','FOR AGENTS','A backend your coding agent can drive.',13362),('nhost','Nhost','GRAPHQL','Firebase alternative with GraphQL.',9398)]),
 toggle_slide(3,N,'PICK BY HOW YOU BUILD','pink','Pick by how you build','by hand or with an agent.',[
 ('appwrite','Appwrite','EVERYTHING','One platform for the whole app.','58.6k'),('InsForge','InsForge','VIBE CODING','Your agent sets up the database.','13.4k'),('nhost','Nhost','GRAPHQL','If your frontend speaks GraphQL.','9.4k')]),
 check_slide(4,N,'START HERE','Your first backend.','One afternoon.',[
 ('appwrite','Appwrite','EASIEST','Sign up or self-host, add auth.'),('InsForge','InsForge','WITH AN AGENT','Let Claude Code wire it up.')],
 '<b>Tip:</b> turn on row-level rules before launch. Open databases are the #1 vibe coding leak.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','BACKEND',['All 4 backends in one list','Which one fits your app','My launch security checklist']))
# G2 Dec 27 analytics
C5('G2',hero_map(N,'FREE · PRIVACY FIRST','6 free analytics tools','without Google',[('PostHog','PostHog'),('umami-software','Umami'),('matomo-org','Matomo'),('rybbit-io','Rybbit'),('openreplay','OpenReplay'),('Openpanel-dev','OpenPanel')],'tools tracking'),
 rank_slide(2,N,'WEB ANALYTICS','purple','Know your visitors','without creepy cookies.',[
 ('umami-software','Umami','NO COOKIES','Privacy-first web and product analytics.',40325),('matomo-org','Matomo','GA ALTERNATIVE','Full control, built-in privacy.',22049),
 ('rybbit-io','Rybbit','SIMPLE','A friendlier Google Analytics alternative.',13352),('Openpanel-dev','OpenPanel','MIXPANEL ALT','Web and product analytics.',7322)]),
 toggle_slide(3,N,'FOR PRODUCT TEAMS','pink','See what users do','replays, funnels, flags.',[
 ('PostHog','PostHog','ALL-IN-ONE','Analytics, replays, flags, experiments.','41.1k'),('openreplay','OpenReplay','REPLAYS','Watch sessions to find bugs.','13.2k')]),
 check_slide(4,N,'START HERE','Add one script today.','Five minutes.',[
 ('umami-software','Umami','BLOGS + SITES','Clean dashboard, no cookie banner.'),('PostHog','PostHog','APPS','When you need funnels and replays.')],
 '<b>Tip:</b> track 3 numbers, not 30. Visitors, signups, the one action that matters.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','STATS',['All 6 tools in one list','Which ones need no cookie banner','The 3 numbers I watch']))
# G3 Dec 28 CMS
C5('G3',hero_editor(N,'FREE · OPEN SOURCE','6 free CMS tools','to run your website',[('strapi','Strapi'),('TryGhost','Ghost'),('payloadcms','Payload'),('directus','Directus'),('decaporg','Decap'),('keystonejs','Keystone')],'posts published'),
 rank_slide(2,N,'HEADLESS CMS','purple','Content, your way','write once, show anywhere.',[
 ('strapi','Strapi','HEADLESS','The leading open-source headless CMS.',73539),('payloadcms','Payload','NEXT.JS','Backend and admin panel in Next.js.',45979),
 ('directus','Directus','ANY DATABASE','Turn your database into a CMS.',38631),('decaporg','Decap CMS','GIT-BASED','A CMS for static site generators.',19502),('keystonejs','Keystone','GRAPHQL','Headless CMS for Node.js.',9994)]),
 toggle_slide(3,N,'FOR WRITERS','pink','Just want to publish?','blogs and newsletters.',[
 ('TryGhost','Ghost','PUBLISHING','Blogs, memberships and newsletters.','55.9k'),('decaporg','Decap CMS','STATIC SITES','Edit Markdown with a nice UI.','19.5k')]),
 check_slide(4,N,'START HERE','Pick by your site.','Blog or app.',[
 ('TryGhost','Ghost','A BLOG','Writing, SEO and emails in one.'),('payloadcms','Payload','AN APP','Content inside your Next.js app.')],
 '<b>Tip:</b> own your content in a CMS, not inside a page builder you cannot leave.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','CMS',['All 6 tools in one list','Blog vs app setup','My SEO checklist']))
# G4 Dec 29 clone a site
C5('G4',hero_clone(N,'FREE · OPEN SOURCE','3 free tools that','turn screenshots into code',[('abi','screenshot-to-code'),('firecrawl','Open Lovable'),('Nutlope','LlamaCoder')],'tools building'),
 rank_slide(2,N,'SCREENSHOT TO CODE','purple','Picture in, code out','HTML, React or Vue.',[
 ('abi','screenshot-to-code','SCREENSHOT','Drop in a screenshot, get clean code.',81409),('firecrawl','open-lovable','CLONE','Recreate a website as a React app.',28950),
 ('Nutlope','llamacoder','ARTIFACTS','Open-source take on Claude Artifacts.',7167)]),
 toggle_slide(3,N,'PICK BY THE INPUT','pink','What do you have?','an image, a URL, an idea.',[
 ('abi','screenshot-to-code','AN IMAGE','A design, a sketch, a screenshot.','81.4k'),('firecrawl','open-lovable','A URL','Start from a live website.','29k'),('Nutlope','llamacoder','AN IDEA','Describe a small app in words.','7.2k')]),
 check_slide(4,N,'START HERE','Try it on your own design.','Ten minutes.',[
 ('abi','screenshot-to-code','FIRST TRY','Screenshot your Figma frame.'),('firecrawl','open-lovable','REBUILD','Modernize your own old site.')],
 '<b>Be fair:</b> clone for learning or your own sites. Copying someone else’s brand is not okay.'),
 end_slide(5,N,'Want all 3 links?','One word in the comments is enough.','CLONE',['All 3 tools in one list','My prompt for cleaner code','How I fix the output']))
# G5 Dec 30 computer use
C5('G5',hero_desktop(N,'FREE · OPEN SOURCE','4 free AI agents that','use your computer',[('trycua','Cua'),('microsoft','OmniParser'),('simular-ai','Agent S'),('OthersideAI','Self-Operating')],'apps opened'),
 rank_slide(2,N,'COMPUTER USE','purple','AI that clicks for you','it sees the screen.',[
 ('trycua','Cua','SANDBOXES','Computer-use drivers and safe sandboxes.',32857),('microsoft','OmniParser','SCREEN PARSER','Turns a screenshot into clickable parts.',25632),
 ('simular-ai','Agent S','AGENT','Open-source computer use agents.',13034),('OthersideAI','Self-Operating Computer','FRAMEWORK','Lets a model operate a computer.',10312)]),
 toggle_slide(3,N,'HOW IT WORKS','pink','Eyes, brain, hands','three parts, three tools.',[
 ('microsoft','OmniParser','EYES','Reads buttons and fields on screen.','25.6k'),('simular-ai','Agent S','BRAIN','Plans the steps.','13k'),('trycua','Cua','HANDS + SAFETY','Runs it in a sandbox, not your real Mac.','32.9k')]),
 check_slide(4,N,'START HERE','Try it safely.','Sandbox first.',[
 ('trycua','Cua','SANDBOX','Run the agent in a virtual desktop.'),('simular-ai','Agent S','FIRST TASK','Something boring, like renaming files.')],
 '<b>Be safe:</b> never give a computer agent your password manager or bank tabs.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','DESKTOP',['All 4 agents in one list','How to set up a sandbox','Tasks I let it do']))
# G6 Dec 31 creator tools
C5('G6',hero_timeline(N,'FREE · OPEN SOURCE','7 free creator tools','with no watermark',[('obsproject','OBS Studio'),('ShareX','ShareX'),('CapSoftware','Cap'),('HandBrake','HandBrake'),('audacity','Audacity'),('mltframework','Shotcut'),('KDE','Kdenlive')],'clips placed'),
 group_slide(2,N,'GROUP 1 OF 2 · RECORD','purple','Record','screen, camera, stream.',[
 ('obsproject','OBS Studio','STREAM + RECORD','Live streaming and screen recording.',80009),('ShareX','ShareX','SCREENSHOTS','Capture any area with one key.',41345),('CapSoftware','Cap','LOOM ALT','Shareable screen recordings.',25517)]),
 rank_slide(3,N,'GROUP 2 OF 2 · EDIT + EXPORT','pink','Edit and export','video and audio.',[
 ('HandBrake','HandBrake','COMPRESS','Shrink and convert any video.',25114),('audacity','Audacity','AUDIO','The classic free audio editor.',19162),
 ('mltframework','Shotcut','VIDEO EDITOR','Cross-platform video editor.',15780),('KDE','Kdenlive','VIDEO EDITOR','Free editor from KDE.',6187)]),
 check_slide(4,N,'START HERE','Your creator kit.','Three apps, zero cost.',[
 ('obsproject','OBS Studio','RECORD','Screen plus face cam.'),('mltframework','Shotcut','EDIT','Cut, caption, export.'),('HandBrake','HandBrake','SHRINK','Smaller files, same quality.')],
 '<b>Tip:</b> clean audio matters more than 4K video. Fix sound in Audacity first.'),
 end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','CREATE',['All 7 tools in one list','My OBS settings','My export settings']))
# G7 Jan 1 AI lists
C5('G7',hero_shelf(N,'FREE · BOOKMARK THESE','5 GitHub lists','to learn AI in 2027',[('Shubhamsaboo','LLM Apps'),('punkpeye','MCP Servers'),('dair-ai','Prompt Guide'),('e2b-dev','AI Agents'),('steven2358','Gen AI')],'lists shelved'),
 rank_slide(2,N,'THE LISTS','purple','Learn from the best lists','free, curated, updated.',[
 ('Shubhamsaboo','awesome-llm-apps','100+ APPS','AI agents, skills and RAG apps to copy.',145569),('punkpeye','awesome-mcp-servers','MCP','A huge list of MCP servers.',98455),
 ('dair-ai','Prompt-Engineering-Guide','GUIDE','Prompting, context, RAG and agents.',80333),('e2b-dev','awesome-ai-agents','AGENTS','A list of autonomous AI agents.',31052),('steven2358','awesome-generative-ai','GEN AI','Modern generative AI projects.',12860)]),
 toggle_slide(3,N,'THE ORDER','pink','Read in this order','one a week.',[
 ('dair-ai','Prompt Engineering Guide','WEEK 1','Learn how to talk to models.','80.3k'),('Shubhamsaboo','awesome-llm-apps','WEEK 2','Copy one app and run it.','146k'),('punkpeye','awesome-mcp-servers','WEEK 3','Connect your tools with MCP.','98.5k')]),
 check_slide(4,N,'START HERE','New year, one habit.','30 minutes a week.',[
 ('dair-ai','Prompt Engineering Guide','THIS WEEK','Read the basics chapter.'),('Shubhamsaboo','awesome-llm-apps','NEXT WEEK','Run one project locally.')],
 '<b>Rule:</b> don’t just star lists. Build one thing from each.'),
 end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','LISTS',['All 5 lists in one place','My 3-week learning plan','The projects I would build first']))
# G8 Jan 2 terminal
C5('G8',hero_panes(N,'FREE · OPEN SOURCE','8 terminal tools','that make you faster',[('junegunn','fzf'),('jesseduffield','lazygit'),('BurntSushi','ripgrep'),('starship','starship'),('sharkdp','bat'),('ajeetdsouza','zoxide'),('atuinsh','atuin'),('eza-community','eza')],'tools running'),
 rank_slide(2,N,'FIND + MOVE','purple','Find anything fast','files, text, folders.',[
 ('junegunn','fzf','FUZZY FIND','Search files and history as you type.',84381),('BurntSushi','ripgrep','SEARCH','Grep, but fast and gitignore-aware.',70235),
 ('ajeetdsouza','zoxide','JUMP','A smarter cd that learns your folders.',40719),('atuinsh','atuin','HISTORY','Shell history that syncs and searches.',32587)]),
 rank_slide(3,N,'SEE + COMMIT','pink','Look better, ship faster','git and output.',[
 ('jesseduffield','lazygit','GIT UI','A terminal UI for git commands.',84052),('sharkdp','bat','READ','cat with syntax highlighting.',61399),
 ('starship','starship','PROMPT','A fast prompt for any shell.',60879),('eza-community','eza','LIST','A modern ls with colors.',24015)]),
 check_slide(4,N,'START HERE','Install 3 tonight.','You will feel it tomorrow.',[
 ('junegunn','fzf','FIRST','Ctrl-R becomes magic.'),('ajeetdsouza','zoxide','SECOND','z proj instead of long paths.'),('jesseduffield','lazygit','THIRD','Stage and commit without typos.')],
 '<b>Tip:</b> your coding agent uses ripgrep too. Faster search, faster agent.'),
 end_slide(5,N,'Want all 8 links?','One word in the comments is enough.','TERMINAL',['All 8 tools in one list','My install script','My shell config']))
# G9 Jan 3 translate video
C5('G9',hero_lang(N,'FREE · OPEN SOURCE','4 free tools to','translate any video',[('jianchang512','pyVideoTrans'),('Huanshere','VideoLingo'),('Kedreamix','Linly-Dubbing'),('yt-dlp','yt-dlp')],'tools translating'),
 rank_slide(2,N,'TRANSLATE + DUB','purple','One video, any language','subtitles and voice.',[
 ('jianchang512','pyvideotrans','TRANSLATE','Translate video, add dubbing and subtitles.',19823),('Huanshere','VideoLingo','SUBTITLES','Subtitle cutting, translation and dubbing.',19377),
 ('Kedreamix','Linly-Dubbing','DUBBING','Multi-language AI dubbing.',3385)]),
 toggle_slide(3,N,'THE HELPER','pink','Get the source file','for your own videos.',[
 ('yt-dlp','yt-dlp','DOWNLOADER','Grab your own uploads in full quality.','210k')]),
 check_slide(4,N,'START HERE','Reach a new country.','One video this week.',[
 ('Huanshere','VideoLingo','SUBTITLES','Start with captions in Spanish.'),('jianchang512','pyvideotrans','DUBBING','Then try a dubbed version.')],
 '<b>Be fair:</b> translate your own videos, or ones you have rights to. Label AI dubbing.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','DUB',['All 4 tools in one list','Which languages to start with','My subtitle workflow']))
print({k:len(v) for k,v in ALL.items()})
