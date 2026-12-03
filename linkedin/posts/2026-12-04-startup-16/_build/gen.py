import json,sys
S=[ # paid, paid_logo, twin, twin_logo, stars(k), licence, desc
("Firebase","firebase.svg","Supabase","supabase.svg",115.8,"Apache-2.0","A Postgres database with auth, storage and instant APIs for web, mobile and AI apps."),
("Notion","notion.svg","AFFiNE","affine.svg",82.0,"MIT core","Docs, whiteboards and planning in one privacy-first knowledge base."),
("1Password","1password.svg","Vaultwarden","vaultwarden.svg",72.1,"AGPL-3.0","A light password server in Rust that works with the Bitwarden apps."),
("Vercel","vercel.svg","Coolify","coolify.svg",67.6,"Apache-2.0","Deploy apps, databases and services on your own server, push to ship."),
("Jira","jira.svg","Plane","plane.svg",63.7,"AGPL-3.0","Project management for tasks, sprints, docs and triage."),
("Figma","figma.svg","Penpot","penpot.svg",63.1,"MPL-2.0","Design and prototyping for product teams, in the browser."),
("HubSpot","hubspot.svg","Twenty","twenty.svg",61.9,"AGPL-3.0 core","An open CRM for contacts, deals and pipelines, built for AI."),
("Calendly","calendly.svg","Cal.diy","caldotcom.svg",50.6,"MIT","Open scheduling: booking links and calendar availability."),
("Postman","postman.svg","Bruno","bruno.svg",48.7,"MIT","An offline API client that saves collections as plain files in git."),
("Intercom","intercom.svg","Chatwoot","chatwoot.svg",41.0,"MIT core","Live chat, email support and an omni-channel help desk."),
("Google Analytics","googleanalytics.svg","Umami","umami.svg",40.6,"MIT","Privacy-focused web analytics with a simple dashboard."),
("Dropbox","dropbox.svg","Nextcloud","nextcloud.svg",37.7,"AGPL-3.0","File sync and sharing on your own server."),
("Zoom","zoom.svg","Jitsi Meet","jitsi.svg",30.3,"Apache-2.0","Secure video calls you host yourself or embed in your app."),
("Loom","loom.svg","Cap","cap.svg",25.9,"AGPL-3.0","Screen recordings you share with a link."),
("Zapier","zapier.svg","Activepieces","activepieces.svg",25.9,"MIT core","Workflow automation and AI agents, about 400 MCP servers ready."),
("Mailchimp","mailchimp.svg","Listmonk","listmonk.svg",24.6,"AGPL-3.0","Newsletters and mailing lists from one self-hosted binary."),
]
A=[
("Cursor","cursor.svg","OpenCode","opencode.svg",230.8,"MIT","The open source coding agent. Runs in your terminal, plugs into many model providers."),
("ChatGPT","openai.svg","Ollama","ollama.svg",189.0,"MIT","Runs open models like Qwen, Gemma, DeepSeek and gpt-oss on your own computer."),
("Adobe Photoshop","adobe.svg","ComfyUI","comfyui.svg",149.8,"GPL-3.0","Generates and edits images and video with open models in a node editor."),
("Replit Agent","replit.svg","OpenHands","openhands.svg",94.8,"MIT","AI-driven development: an agent that writes code and runs commands for you."),
("NotebookLM","notebooklm.svg","Open Notebook","opennotebook.png",42.4,"MIT","An open source take on NotebookLM, with more flexibility and features."),
("Perplexity","perplexity.svg","Vane (was Perplexica)","vane.png",38.4,"MIT","An AI answering engine that searches the web and cites its sources."),
("GitHub Copilot","githubcopilot.svg","Continue","continue.png",36.6,"Apache-2.0","An open source coding agent inside VS Code and JetBrains."),
("remove.bg","removedotbg.svg","rembg","rembg-mark.png",25.9,"MIT","Removes image backgrounds offline, from the command line or Python."),
("Zapier","zapier.svg","Activepieces","activepieces.svg",25.9,"MIT core","Workflow automation and AI agents, about 400 MCP servers ready."),
("DeepL","deepl.svg","LibreTranslate","libretranslate.svg",17.9,"AGPL-3.0","A machine translation API you self-host. Works offline."),
("Grammarly","grammarly.svg","LanguageTool","languagetool.svg",15.3,"LGPL-2.1","Style and grammar checker for 25+ languages."),
("Suno","suno.svg","ACE-Step","acestep-mark.png",5.2,"Apache-2.0","A music generation model: text and lyrics in, full songs out."),
]
COL=["#6D28D9","#C026D3","#EA580C","#DB2777","#0D9488","#4F46E5","#D97706","#7C3AED","#0891B2","#BE185D","#65A30D","#9333EA","#E11D48","#0284C7","#CA8A04","#A21CAF"]
CSS=open('style.css').read()
def build(name,data,h1a,h1b,subb,dense):
    n=len(data)
    L=''.join(f'<div class="pr" data-i="{i}"><img src="logos/{p[1]}"><div><b>{p[0]}</b><span>paid plan</span><em class="x">cancelled</em></div></div>' for i,p in enumerate(data))
    M=''.join(f'<div class="ar" data-i="{i}">→</div>' for i in range(n))
    R=''.join(f'<div class="fr" data-i="{i}" style="--c:{COL[i%len(COL)]}"><img src="logos/{p[3]}"><div class="fx"><div class="fh"><b>{p[2]}</b><span class="star"><i class="st"></i><span class="sv" data-v="{p[4]}">{p[4]:.1f}k</span></span><span class="lc">{p[5]}</span></div><p>{p[6]}</p></div></div>' for i,p in enumerate(data))
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{'dense' if dense else 'roomy'}"><div class="page">
<h1>{h1a}<br><span class="acc">{h1b}</span></h1>
<div class="sub"><p><b>{subb}</b> Stars read Dec 3, 2026.</p><div class="by"><span class="stk"><span class="rg"></span><img src="face.png"></span><span class="nm">Muhammad Shadab Shams</span></div></div>
<div class="heads"><span class="hl">The paid stack</span><span></span><span class="hr">The $0 stack · all open source</span></div>
<div class="grid"><div class="L">{L}</div><div class="M">{M}</div><div class="R">{R}</div></div>
<div class="rt"><span><b>$0 in licences for all {n}.</b> You still pay for a server or hardware, an API key if you pick one, and an hour of setup.</span><b class="acc big">$0</b></div>
<div class="foot2"><img src="logos/substack.svg"> <b>Free weekly AI build guide:</b> <span class="url">shadabdoai.substack.com</span></div>
</div><script>{open('anim.js').read().replace('__N__',str(n))}</script></body></html>'''
    open(name+'.html','w').write(html)
build('startup16',S,'16 paid apps in a startup stack,','and their free open source twins','Same jobs. Sorted by GitHub stars.',True)
build('ai12',A,'12 AI apps you pay for,','and their free open source twins','Same jobs. Sorted by GitHub stars.',False)
