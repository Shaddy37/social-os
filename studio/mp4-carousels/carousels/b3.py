exec(open('/home/user/work/shs/shs.py').read()); exec(open('/home/user/work/shs/covers.py').read()); exec(open('/home/user/work/shs/hero2.py').read()); exec(open('/home/user/work/shs/hero3.py').read())
ALL={}
# E1 Dec 9 AI search
N=5; P=[]
P.append(hero_search(N,'FREE · OPEN SOURCE','6 free AI search tools','that cite their sources',[('searxng','SearXNG'),('zaidmukaddam','Scira'),('miurla','Morphic'),('InternLM','MindSearch'),('stanford-oval','STORM'),('assafelovic','GPT Researcher')],'sources found','free Perplexity alternative'))
P.append(rank_slide(2,N,'GROUP 1 OF 2 · SEARCH','purple','AI search','ask, get answers with links.',[
 ('searxng','SearXNG','METASEARCH','Private search. No tracking, no profiles.',39820),('zaidmukaddam','Scira','MINIMAL','A clean AI search engine that cites sources.',11955),
 ('miurla','Morphic','GENERATIVE UI','AI search with answers built as UI.',9355),('InternLM','MindSearch','MULTI-AGENT','Several agents search the web together.',6943)]))
P.append(toggle_slide(3,N,'GROUP 2 OF 2 · DEEP RESEARCH','pink','Deep research','a full report, not a snippet.',[
 ('stanford-oval','STORM','STANFORD','Researches a topic, writes a cited report.','31.9k'),('assafelovic','GPT Researcher','AGENT','Deep research on any data, any model.','30.9k')]))
P.append(check_slide(4,N,'START HERE','Try 2 this week.','One for quick answers, one for reports.',[
 ('zaidmukaddam','Scira','QUICK ANSWERS','Ask anything, every answer has links.'),('stanford-oval','STORM','LONG REPORTS','Give it a topic, get a cited write-up.')],
 '<b>Tip:</b> click the sources. A cited answer is only as good as the page behind it.'))
P.append(end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','SEARCH',['All 6 tools in one list','Which ones you can self-host','My deep research prompt']))
ALL['E1']=emit('E1',P)
# E2 Dec 10 fine-tuning
N=5; P=[]
P.append(hero_train(N,'FREE · OPEN SOURCE','6 free tools to','train your own AI',[('unslothai','Unsloth'),('huggingface','PEFT'),('huggingface','TRL'),('modelscope','ms-swift'),('axolotl-ai-cloud','Axolotl'),('meta-pytorch','torchtune')],'tools trained'))
P.append(rank_slide(2,N,'GROUP 1 OF 2 · TRAINERS','purple','Fine-tune a model','teach it your style and data.',[
 ('unslothai','Unsloth','LOCAL UI','Run and train models from one local app.',80128),('modelscope','ms-swift','600+ MODELS','Fine-tune 600+ text and 300+ vision models.',16161),
 ('axolotl-ai-cloud','Axolotl','ONE CONFIG','Set up a training run from one config file.',12747),('meta-pytorch','torchtune','PYTORCH','A PyTorch-native post-training library.',5823)]))
P.append(group_slide(3,N,'GROUP 2 OF 2 · BUILDING BLOCKS','pink','The building blocks','what the trainers use inside.',[
 ('huggingface','PEFT','LORA','Light fine-tuning that fits on small GPUs.',21914),('huggingface','TRL','REINFORCEMENT','Train models with reinforcement learning.',19807)],cmd='$ pip install unsloth'))
P.append(check_slide(4,N,'START HERE','Your first fine-tune.','One tool, one small model.',[
 ('unslothai','Unsloth','START','Use its free notebooks, no setup.'),('huggingface','PEFT','LEARN','Read how LoRA works in 10 minutes.')],
 '<b>Honest note:</b> training needs a GPU. Start with a small model and 100 good examples, not a huge one.'))
P.append(end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','TRAIN',['All 6 tools in one list','Which GPU each one needs','My first dataset template']))
ALL['E2']=emit('E2',P)
# E3 Dec 11 browser agents
N=5; P=[]
P.append(hero_browser(N,'FREE · OPEN SOURCE','7 free AI agents','that use your browser',[('browser-use','Browser Use'),('microsoft','Playwright'),('browserbase','Stagehand'),('Skyvern-AI','Skyvern'),('lightpanda-io','Lightpanda'),('nanobrowser','Nanobrowser'),('steel-dev','Steel')],'tabs opened'))
P.append(rank_slide(2,N,'GROUP 1 OF 2 · AGENTS','purple','Browser agents','they click and type for you.',[
 ('browser-use','Browser Use','PYTHON','Open-source library for AI browser agents.',121908),('microsoft','Playwright MCP','MCP','Gives your coding agent a real browser.',40084),
 ('browserbase','Stagehand','SDK','Extract data and act on any website.',26130),('Skyvern-AI','Skyvern','WORKFLOWS','Automate browser workflows with AI.',23502)]))
P.append(group_slide(3,N,'GROUP 2 OF 2 · BROWSERS','pink','Browsers for agents','built for AI, not for you.',[
 ('lightpanda-io','Lightpanda','HEADLESS','A headless browser designed for AI.',42457),('nanobrowser','Nanobrowser','EXTENSION','Runs inside your logged-in Chrome.',14378),('steel-dev','Steel','SANDBOX','A browser API for agents and apps.',8007)],cmd='$ npx @playwright/mcp@latest'))
P.append(check_slide(4,N,'START HERE','No code? Start here.','Pick by how you work.',[
 ('nanobrowser','Nanobrowser','NO CODE','A Chrome extension. Type the task.'),('microsoft','Playwright MCP','CODING AGENT','Add it to your agent in one line.')],
 '<b>Be safe:</b> test agents on a spare account first. Never hand one your bank login.'))
P.append(end_slide(5,N,'Want all 7 links?','One word in the comments is enough.','BROWSE',['All 7 agents in one list','The one-line setup for each','Tasks I hand to them']))
ALL['E3']=emit('E3',P)
# E4 Dec 12 RAG
N=5; P=[]
P.append(hero_rag(N,'FREE · OPEN SOURCE','6 free tools to','chat with your files',[('infiniflow','RAGFlow'),('docling-project','Docling'),('run-llama','LlamaIndex'),('HKUDS','LightRAG'),('microsoft','GraphRAG'),('deepset-ai','Haystack')],'tools indexed'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · READ YOUR FILES','purple','Read your files','PDFs, docs, slides, sheets.',[
 ('infiniflow','RAGFlow','ALL-IN-ONE','A full RAG app with a web UI.',94634),('docling-project','Docling','PARSER','Turns PDFs and docs into AI-ready text.',70958),('run-llama','LlamaIndex','FRAMEWORK','Document processing for AI apps.',52992)],cmd='$ docling report.pdf'))
P.append(group_slide(3,N,'GROUP 2 OF 2 · SMARTER ANSWERS','pink','Smarter answers','connect facts, not just chunks.',[
 ('HKUDS','LightRAG','FAST','Simple and fast retrieval for LLMs.',40843),('microsoft','GraphRAG','GRAPH','Builds a knowledge graph from your data.',36732),('deepset-ai','Haystack','PIPELINES','Build retrieval and agent pipelines.',27099)]))
P.append(check_slide(4,N,'START HERE','Two ways in.','App or code, your call.',[
 ('infiniflow','RAGFlow','APP','Upload files, ask questions in a UI.'),('docling-project','Docling','CODE','Clean text first, better answers after.')],
 '<b>Rule:</b> bad input, bad answers. Clean your files before you index them.'))
P.append(end_slide(5,N,'Want all 6 links?','One word in the comments is enough.','DOCS',['All 6 tools in one list','App vs code, which fits you','My file cleanup checklist']))
ALL['E4']=emit('E4',P)
# E5 Dec 13 memory
N=5; P=[]
P.append(hero_memory(N,'FREE · OPEN SOURCE','4 free tools that','give AI a memory',[('mem0ai','Mem0'),('topoteretes','Cognee'),('getzep','Graphiti'),('letta-ai','Letta')],'memories saved'))
P.append(rank_slide(2,N,'AGENT MEMORY','purple','Memory for AI','it remembers you next time.',[
 ('mem0ai','Mem0','MEMORY LAYER','Drop-in memory for AI agents and apps.',69413),('topoteretes','Cognee','MEMORY PLATFORM','Long-term memory, works with small models.',33544),
 ('getzep','Graphiti','KNOWLEDGE GRAPH','Real-time knowledge graphs for agents.',33047),('letta-ai','Letta','STATEFUL','Agents that learn and improve over time.',25531)]))
P.append(toggle_slide(3,N,'HOW THEY REMEMBER','pink','Pick by the job','facts, links or a whole agent.',[
 ('mem0ai','Mem0','FACTS','Saves what users tell your app.','69.4k'),('getzep','Graphiti','LINKS','Tracks how facts connect and change.','33k'),('letta-ai','Letta','AGENTS','A full agent with memory built in.','25.5k')]))
P.append(check_slide(4,N,'START HERE','Add memory today.','One for apps, one for agents.',[
 ('mem0ai','Mem0','YOUR APP','A few lines and your chatbot remembers.'),('letta-ai','Letta','YOUR AGENT','When the agent itself should learn.')],
 '<b>Privacy:</b> memory means stored user data. Tell people what you save and let them delete it.'))
P.append(end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','MEMORY',['All 4 tools in one list','Which one fits your project','My memory prompt template']))
ALL['E5']=emit('E5',P)
# E6 Dec 14 transcription
N=5; P=[]
P.append(hero_caption(N,'FREE · OPEN SOURCE','5 free tools to','turn speech into text',[('openai','Whisper','the original speech model'),('ggml-org','whisper.cpp','runs it fast on your laptop'),('SYSTRAN','faster-whisper','lighter and quicker'),('m-bain','WhisperX','word timestamps and speakers'),('chidiwilliams','Buzz','a desktop app, works offline')],'tools transcribing','Your voice becomes text. Free.'))
P.append(rank_slide(2,N,'SPEECH TO TEXT','purple','Transcribe anything','calls, videos, voice notes.',[
 ('openai','Whisper','OPENAI','Robust speech recognition, open weights.',113379),('ggml-org','whisper.cpp','C/C++','Whisper ported to fast C/C++.',55472),
 ('SYSTRAN','faster-whisper','FASTER','Faster Whisper with CTranslate2.',26974),('m-bain','WhisperX','TIMESTAMPS','Word-level timestamps and speakers.',25638),('chidiwilliams','Buzz','DESKTOP APP','Transcribe and translate offline.',23037)]))
P.append(toggle_slide(3,N,'FOR CREATORS','pink','Pick by the job','subtitles, notes, speed.',[
 ('m-bain','WhisperX','SUBTITLES','Captions timed to every word.','25.6k'),('chidiwilliams','Buzz','NO CODE','Drag in a file, get the text.','23k'),('ggml-org','whisper.cpp','SPEED','Fast on a normal laptop, even a Mac.','55.5k')]))
P.append(check_slide(4,N,'START HERE','Start in 2 minutes.','No subscription needed.',[
 ('chidiwilliams','Buzz','DOWNLOAD','Install it, drop in an audio file.'),('m-bain','WhisperX','FOR REELS','Word timing for animated captions.')],
 '<b>Tip:</b> record in a quiet room. Clean audio beats a bigger model.'))
P.append(end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','TEXT',['All 5 tools in one list','My caption workflow','Which one is fastest']))
ALL['E6']=emit('E6',P)
# E7 Dec 15 design
N=5; P=[]
P.append(hero_canvas(N,'FREE · OPEN SOURCE','4 free design tools','that you can own',[('excalidraw','Excalidraw'),('penpot','Penpot'),('tldraw','tldraw'),('onlook-dev','Onlook')],'designers online'))
P.append(rank_slide(2,N,'DESIGN · WHITEBOARD','purple','Design for free','sketch, design, ship.',[
 ('excalidraw','Excalidraw','WHITEBOARD','Hand-drawn style diagrams in the browser.',136219),('penpot','Penpot','DESIGN','Open-source design platform for teams.',62689),
 ('tldraw','tldraw','CANVAS SDK','Build infinite canvas apps in React.',51558),('onlook-dev','Onlook','DESIGN IN CODE','Edit your real React app visually with AI.',27863)]))
P.append(toggle_slide(3,N,'SWAP THE PAID ONE','pink','Free swaps','same job, no seat fees.',[
 ('penpot','Penpot','FOR FIGMA','UI design and prototypes.','62.7k'),('excalidraw','Excalidraw','FOR MIRO','Quick boards and diagrams.','136k'),('onlook-dev','Onlook','FOR VIBE CODERS','Design straight on your code.','27.9k')]))
P.append(check_slide(4,N,'START HERE','Open one now.','Both run in your browser.',[
 ('excalidraw','Excalidraw','30 SECONDS','Open it and start drawing.'),('penpot','Penpot','REAL UI','Design screens and hand off to devs.')],
 '<b>Why open source?</b> your files stay yours, even if a company changes its pricing.'))
P.append(end_slide(5,N,'Want all 4 links?','One word in the comments is enough.','DRAW',['All 4 tools in one list','How to self-host Penpot','My wireframe template']))
ALL['E7']=emit('E7',P)
# E8 Dec 16 data
N=5; P=[]
P.append(hero_data(N,'FREE · OPEN SOURCE','5 free tools to','talk to your data',[('sinaptik-ai','PandasAI'),('eosphoros-ai','DB-GPT'),('Canner','WrenAI'),('apache','Superset'),('metabase','Metabase')],'tools connected','which month sold the most?'))
P.append(group_slide(2,N,'GROUP 1 OF 2 · ASK IN ENGLISH','purple','Ask in English','no SQL needed.',[
 ('sinaptik-ai','PandasAI','CSV + SQL','Chat with your CSVs and databases.',23965),('eosphoros-ai','DB-GPT','DATA AGENT','An open-source AI data assistant.',20327),('Canner','WrenAI','TEXT TO SQL','Questions in, SQL and charts out.',18384)],cmd='$ pip install pandasai'))
P.append(group_slide(3,N,'GROUP 2 OF 2 · DASHBOARDS','pink','Dashboards','share the numbers with your team.',[
 ('apache','Superset','APACHE','Data exploration and visualization.',75650),('metabase','Metabase','EASY BI','Simple dashboards anyone can use.',50495)]))
P.append(check_slide(4,N,'START HERE','Pick by your data.','A file or a database.',[
 ('sinaptik-ai','PandasAI','A FILE','Ask questions about a CSV.'),('metabase','Metabase','A DATABASE','Dashboards your team can read.')],
 '<b>Check it:</b> AI can write wrong SQL. Look at the query before you trust the chart.'))
P.append(end_slide(5,N,'Want all 5 links?','One word in the comments is enough.','ASK',['All 5 tools in one list','File vs database setup','My favorite first questions']))
ALL['E8']=emit('E8',P)
