exec(open('/home/user/work/shs/shs.py').read()); exec(open('/home/user/work/shs/covers.py').read()); exec(open('/home/user/work/shs/hero2.py').read()); exec(open('/home/user/work/shs/hero3.py').read()); exec(open('/home/user/work/shs/hero4.py').read())
ALL={}
def C5(key,hero,s2,s3,s4,s5):
    ALL[key]=emit(key,[hero,s2,s3,s4,s5])
N=5
# F1 Dec 17 deploy
C5('F1',hero_deploy(N,'FREE · SELF-HOSTED','Your own Vercel','with 5 free tools',[('coollabsio','Coolify'),('Dokploy','Dokploy'),('dokku','Dokku'),('caprover','CapRover'),('basecamp','Kamal')],'servers ready'),
 rank_slide(2,N,'DEPLOY ON YOUR SERVER','purple','Deploy for free','push code, it goes live.',[
 ('coollabsio','Coolify','360+ SERVICES','Self-hosted Vercel, Heroku and Netlify.',66415),('Dokploy','Dokploy','PAAS','Open-source alternative to Vercel.',38671),
 ('dokku','Dokku','HEROKU STYLE','A Docker-powered PaaS on your server.',32235),('caprover','CapRover','DOCKER + NGINX','Scalable PaaS with one-click apps.',15210),('basecamp','Kamal','CLI','Deploy web apps anywhere, from 37signals.',14754)]),
 toggle_slide(3,N,'PICK BY HOW YOU WORK','pink','Click or command','dashboard people vs terminal people.',[
 ('coollabsio','Coolify','DASHBOARD','Click to deploy apps and databases.','66.4k'),('Dokploy','Dokploy','DASHBOARD','Clean UI, backups built in.','38.7k'),('basecamp','Kamal','TERMINAL','One config file, one deploy command.','14.8k')]),
 check_slide(4,N,'START HERE','Your first deploy.','One server, one tool.',[
 ('coollabsio','Coolify','EASIEST','Install on a VPS, connect GitHub.'),('basecamp','Kamal','FOR DEVS','If you live in the terminal.')],
 '<b>Honest note:</b> the tools are free, the server is not. A small VPS is enough to start.'),
 end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','DEPLOY',['All 5 tools in one list','The VPS setup I use','My deploy checklist']))
# F2 Dec 18 OCR
C5('F2',hero_ocr(N,'FREE · OPEN SOURCE','6 free tools to','read any PDF or scan',[('opendatalab','MinerU'),('datalab-to','Marker'),('allenai','olmOCR'),('PaddlePaddle','PaddleOCR'),('tesseract-ocr','Tesseract'),('datalab-to','Surya')],'pages read'),
 group_slide(2,N,'GROUP 1 OF 2 · PDF TO MARKDOWN','purple','PDF to Markdown','clean text your AI can read.',[
 ('opendatalab','MinerU','DOCS TO MD','PDFs and Office docs to Markdown or JSON.',84271),('datalab-to','Marker','FAST','PDF to Markdown and JSON, high accuracy.',41049),('allenai','olmOCR','ALLEN AI','Turns PDFs into clean text for LLMs.',19844)],cmd='$ marker_single invoice.pdf'),
 group_slide(3,N,'GROUP 2 OF 2 · OCR ENGINES','pink','OCR engines','read text from any image.',[
 ('PaddlePaddle','PaddleOCR','100+ LANGUAGES','Turns PDFs and images into structured data.',93120),('tesseract-ocr','Tesseract','CLASSIC','The open-source OCR engine since forever.',77640),('datalab-to','Surya','LAYOUT','OCR, layout and tables in 90+ languages.',21618)]),
 check_slide(4,N,'START HERE','Pick by your file.','Digital PDF or a photo.',[
 ('datalab-to','Marker','PDFS','Fast Markdown from normal PDFs.'),('PaddlePaddle','PaddleOCR','SCANS','Photos, receipts and many languages.')],
 '<b>Tip:</b> check tables by hand. They are the first thing OCR gets wrong.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','PDF',['All 6 tools in one list','Which one for scans','My PDF to AI workflow']))
# F3 Dec 19 Claude Code add-ons
C5('F3',hero_slash(N,'FREE · CLAUDE CODE','5 free add-ons','for Claude Code',[('hesreallyhim','awesome-claude-code','the best skills, hooks and tools'),('wshobson','agents','plugins and subagents'),('musistudio','claude-code-router','route to other models'),('SuperClaude-Org','SuperClaude','commands and personas'),('siteboon','CloudCLI','Claude Code on your phone')],'add-ons loaded'),
 rank_slide(2,N,'ADD-ONS · LIVE STARS','purple','Level up Claude Code','free and open source.',[
 ('hesreallyhim','awesome-claude-code','THE LIST','Skills, hooks, status lines and plugins.',58711),('wshobson','agents','PLUGINS','Agents and skills for 7 coding tools.',42862),
 ('musistudio','claude-code-router','ROUTER','Use other models behind Claude Code.',38348),('SuperClaude-Org','SuperClaude','FRAMEWORK','Commands, personas and methods.',23953),('siteboon','CloudCLI','WEB UI','Run your sessions from phone or web.',14744)]),
 toggle_slide(3,N,'PICK BY THE PROBLEM','pink','What do you need?','one add-on per problem.',[
 ('musistudio','claude-code-router','CHEAPER','Send easy tasks to cheaper models.','38.3k'),('siteboon','CloudCLI','MOBILE','Check your agent away from the desk.','14.7k'),('wshobson','agents','SPECIALISTS','Subagents for review, tests, docs.','42.9k')]),
 check_slide(4,N,'START HERE','Add 2 tonight.','Ten minutes, real difference.',[
 ('hesreallyhim','awesome-claude-code','BROWSE','Pick one hook and one skill.'),('wshobson','agents','INSTALL','Add a reviewer subagent.')],
 '<b>Rule:</b> add one thing at a time. If output gets worse, you know what to remove.'),
 end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','CLAUDE',['All 5 add-ons in one list','My Claude Code setup','The hooks I actually use']))
# F4 Dec 20 security
C5('F4',hero_shield(N,'FREE · SHIP SAFE','6 free scanners','before you ship',[('gitleaks','Gitleaks'),('trufflesecurity','TruffleHog'),('semgrep','Semgrep'),('aquasecurity','Trivy'),('projectdiscovery','Nuclei'),('zaproxy','ZAP')],'scanners on'),
 group_slide(2,N,'GROUP 1 OF 2 · LEAKED KEYS','purple','Find leaked keys','before a bot finds them.',[
 ('gitleaks','Gitleaks','SECRETS','Finds API keys and passwords in git.',31301),('trufflesecurity','TruffleHog','VERIFY','Finds leaked credentials and checks them.',29609)],cmd='$ gitleaks git -v'),
 rank_slide(3,N,'GROUP 2 OF 2 · BUGS + HOLES','pink','Find the holes','code, packages, live site.',[
 ('aquasecurity','Trivy','EVERYTHING','Vulnerabilities, misconfigs and secrets.',39682),('projectdiscovery','Nuclei','LIVE APPS','Fast vulnerability scanner with templates.',33248),
 ('semgrep','Semgrep','CODE','Static analysis that reads like your code.',17919),('zaproxy','ZAP','WEB APPS','Test your web app like an attacker.',16256)]),
 check_slide(4,N,'START HERE','Vibe coded an app?','Run these 2 first.',[
 ('gitleaks','Gitleaks','KEYS','Make sure no secret is in your repo.'),('aquasecurity','Trivy','PACKAGES','Check your dependencies for known holes.')],
 '<b>Be fair:</b> only scan apps and servers you own or have permission to test.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','SAFE',['All 6 scanners in one list','My pre-launch checklist','The 2 commands I run']))
# F5 Dec 21 music
PAT=['1000100010001000','0010001000100010','1010101010101010','0000100100001001','1001000010010000','0100010001000100']
C5('F5',hero_beat(N,'FREE · OPEN SOURCE','6 free tools to','make music with AI',[('facebookresearch','AudioCraft'),('multimodal-art-projection','YuE'),('ace-step','ACE-Step'),('ASLP-lab','DiffRhythm'),('suno-ai','Bark'),('riffusion','Riffusion')],'tracks playing',PAT),
 rank_slide(2,N,'GROUP 1 OF 2 · SONGS','purple','Make full songs','prompt in, track out.',[
 ('facebookresearch','AudioCraft','MUSICGEN','MusicGen, from text or a melody.',23951),('multimodal-art-projection','YuE','FULL SONGS','Music generation with covers and editing.',13702),
 ('ace-step','ACE-Step','FOUNDATION','A step toward a music foundation model.',5106),('ASLP-lab','DiffRhythm','FAST','Full-length songs with latent diffusion.',2371)]),
 toggle_slide(3,N,'GROUP 2 OF 2 · SOUND','pink','Sounds and loops','effects, voices, live loops.',[
 ('suno-ai','Bark','AUDIO','Text to speech, music and sound effects.','39.4k'),('riffusion','Riffusion','REAL TIME','Stable diffusion for live music loops.','3.9k')]),
 check_slide(4,N,'START HERE','Your first track.','One prompt, one minute.',[
 ('facebookresearch','AudioCraft','EASY','Short clips from a text prompt.'),('multimodal-art-projection','YuE','AMBITIOUS','Full songs with vocals.')],
 '<b>Check licenses:</b> some model weights are non-commercial. Read before you use a track in a paid project.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','MUSIC',['All 6 tools in one list','Which ones run on a laptop','My prompt formula for tracks']))
# F6 Dec 22 animate
C5('F6',hero_face(N,'FREE · OPEN SOURCE','4 free tools that','make photos talk',[('OpenTalker','SadTalker','talking head'),('fudan-generative-vision','Hallo','portrait video'),('TMElyralab','MuseTalk','real-time lips'),('bytedance','LatentSync','lip sync')],'faces animated'),
 rank_slide(2,N,'PHOTO TO VIDEO','purple','Make it talk','one photo plus audio.',[
 ('OpenTalker','SadTalker','CVPR 2023','A talking face from one image and audio.',14218),('fudan-generative-vision','Hallo','PORTRAITS','Audio-driven portrait animation.',8679),
 ('TMElyralab','MuseTalk','REAL TIME','High quality real-time lip sync.',7030),('bytedance','LatentSync','BYTEDANCE','Lip sync built on stable diffusion.',6320)]),
 toggle_slide(3,N,'PICK BY THE JOB','pink','Pick by the job','from a photo or a video.',[
 ('OpenTalker','SadTalker','FROM A PHOTO','Still image becomes a talking head.','14.2k'),('bytedance','LatentSync','FROM A VIDEO','Match lips to new audio.','6.3k'),('TMElyralab','MuseTalk','LIVE','Fast enough for real time.','7k')]),
 check_slide(4,N,'START HERE','Try it the right way.','Your face, your voice.',[
 ('OpenTalker','SadTalker','FIRST TRY','Use your own photo and voice memo.'),('bytedance','LatentSync','DUBBING','Translate your own video, keep the lips.')],
 '<b>Consent first:</b> never animate someone without permission, and label AI video as AI.'),
 end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','ANIMATE',['All 4 tools in one list','Which GPU each needs','How I label AI video']))
# F7 Dec 23 3D
C5('F7',hero_cube(N,'FREE · OPEN SOURCE','5 free tools to','turn images into 3D',[('Tencent-Hunyuan','Hunyuan3D'),('microsoft','TRELLIS'),('VAST-AI-Research','TripoSR'),('microsoft','TRELLIS.2'),('Tencent-Hunyuan','Hunyuan3D 2.1')],'models built'),
 rank_slide(2,N,'IMAGE TO 3D','purple','One photo to 3D','for games, print, AR.',[
 ('Tencent-Hunyuan','Hunyuan3D-2','TENCENT','High-res 3D assets with textures.',15546),('microsoft','TRELLIS','MICROSOFT','Structured latents for 3D generation.',14396),
 ('microsoft','TRELLIS.2','NEW','Compact structured latents for 3D.',13192),('VAST-AI-Research','TripoSR','FAST','3D from a single image, fast.',7462),('Tencent-Hunyuan','Hunyuan3D-2.1','PBR','Production-ready materials.',4547)]),
 toggle_slide(3,N,'PICK BY THE JOB','pink','Pick by the job','speed or quality.',[
 ('VAST-AI-Research','TripoSR','SPEED','Quick drafts from one image.','7.5k'),('Tencent-Hunyuan','Hunyuan3D-2','QUALITY','Detailed meshes with texture.','15.5k'),('microsoft','TRELLIS','FLEXIBLE','Text or image to 3D.','14.4k')]),
 check_slide(4,N,'START HERE','Your first 3D model.','Clean photo, plain background.',[
 ('VAST-AI-Research','TripoSR','FIRST TRY','Fast result, learn the workflow.'),('Tencent-Hunyuan','Hunyuan3D-2','FINAL','When it has to look good.')],
 '<b>Tip:</b> one object, centered, plain background. Messy photos make messy meshes.'),
 end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','3D',['All 5 tools in one list','Which GPU you need','Photo tips for clean meshes']))
# F8 Dec 24 learn to code
C5('F8',hero_road(N,'FREE · GITHUB','6 GitHub repos','that teach you to code',[('freeCodeCamp','freeCodeCamp'),('TheAlgorithms','The Algorithms'),('public-apis','Public APIs'),('codecrafters-io','Build your own X'),('donnemartin','System Design'),('jwasham','CS Study Plan')],'steps unlocked'),
 rank_slide(2,N,'THE MOST STARRED','purple','Learn for free','2.5M stars between them.',[
 ('codecrafters-io','build-your-own-x','BUILD','Rebuild real tech from scratch.',565172),('public-apis','public-apis','PRACTICE','A huge list of free APIs to build with.',501144),
 ('freeCodeCamp','freeCodeCamp','CURRICULUM','Learn math, code and CS for free.',459557),('donnemartin','system-design-primer','DESIGN','How large systems are built.',379001),('jwasham','coding-interview-university','STUDY PLAN','A full CS study plan.',364945)]),
 toggle_slide(3,N,'THE ORDER','pink','Do them in order','beginner to builder.',[
 ('freeCodeCamp','freeCodeCamp','STEP 1','Basics with real exercises.','460k'),('TheAlgorithms','TheAlgorithms/Python','STEP 2','Read how algorithms really work.','226k'),('codecrafters-io','build-your-own-x','STEP 3','Build a real thing yourself.','565k')]),
 check_slide(4,N,'START HERE','30 minutes a day.','Consistency beats bootcamps.',[
 ('freeCodeCamp','freeCodeCamp','DAILY','One lesson a day, every day.'),('public-apis','public-apis','WEEKEND','Build one tiny app with a free API.')],
 '<b>Tip:</b> use AI to explain, not to finish. You learn what you type yourself.'),
 end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','START',['All 6 repos in one list','The order I would follow','A 30-day plan']))
# F9 Dec 25 eval
C5('F9',hero_tests(N,'FREE · OPEN SOURCE','5 free tools to','test your AI app',[('langfuse','Langfuse'),('promptfoo','promptfoo'),('comet-ml','Opik'),('confident-ai','DeepEval'),('Arize-ai','Phoenix')],'tests running'),
 rank_slide(2,N,'EVALS + TRACING','purple','Test your AI','before users find the bugs.',[
 ('langfuse','Langfuse','PLATFORM','Tracing, evals and prompt management.',37790),('promptfoo','promptfoo','CLI','Test prompts, agents and RAG. Red teaming.',27618),
 ('comet-ml','Opik','DEBUG','Trace, evaluate and monitor LLM apps.',23496),('confident-ai','DeepEval','PYTHON','The LLM evaluation framework.',19633),('Arize-ai','Phoenix','OBSERVABILITY','AI observability and evaluation.',12397)]),
 toggle_slide(3,N,'PICK BY THE JOB','pink','Pick by the job','test, trace or both.',[
 ('promptfoo','promptfoo','TEST','Compare prompts and models side by side.','27.6k'),('langfuse','Langfuse','TRACE','See every call your app makes.','37.8k'),('confident-ai','DeepEval','IN CODE','Evals like unit tests in Python.','19.6k')]),
 check_slide(4,N,'START HERE','Write 5 tests today.','Then change the prompt.',[
 ('promptfoo','promptfoo','FIRST TESTS','5 real questions, 5 checks.'),('langfuse','Langfuse','IN PRODUCTION','Watch what users actually ask.')],
 '<b>Rule:</b> never change a prompt without rerunning the tests. Vibes are not a test suite.'),
 end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','TEST',['All 5 tools in one list','My first 5 test cases','How I compare prompts']))
print({k:len(v) for k,v in ALL.items()})
