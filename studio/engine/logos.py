import os as _os
STUDIO=globals().get('STUDIO') or _os.environ.get('STUDIO') or _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import os,re,json
K=STUDIO+'/logos'; SI=K+'/si'; REPO=K+'/repo'; CACHE=K+'/cache'
PREF={'claude','openai','deepseek','claudecode','codex','opencode'}
HEX={'gemini':'8E75B2','linkedin':'0A66C2','mistral':'FA520F','grok':'000000','lovable':'FF4F7B','midjourney':'000000','elevenlabs':'000000','suno':'000000','kling':'000000','runway':'000000','meta':'0866FF','nvidia':'76B900','xbox':'107C10','playstation':'0070D1','steam':'000000','wordpress':'21759B','zapier':'FF4F00','notebooklm':'000000','android':'34A853','windows':'0078D4','windows11':'0078D4','typescript':'3178C6','nodedotjs':'5FA04E','vim':'019733','epicgames':'000000','minecraft':'62B47A','fortnite':'000000','pubg':'F2A900','intel':'0071C5','amd':'ED1C24','higgsfield':'000000','sublimetext':'FF9800','notepadplusplus':'90E59A','gnubash':'4EAA25','youtube':'FF0000','instagram':'FF0069','snapchat':'FFFC00','spotify':'1DB954','netflix':'E50914','slack':'4A154B','gmail':'EA4335','stripe':'635BFF','googlecalendar':'4285F4','zoom':'0B5CFF','discord':'5865F2','whatsapp':'25D366','telegram':'26A5E4','signal':'3A76F0','canva':'00C4CC','figma':'F24E1E','davinciresolve':'233A51','obsstudio':'302E31','blender':'E87D0D','python':'3776AB','visualstudiocode':'007ACC','cloudflare':'F38020','perplexity':'1FB8CD','googlegemini':'8E75B2','huggingface':'FFD21E','duolingo':'58CC02','obsidian':'7C3AED','googlesearchconsole':'458CF5','googlechrome':'4285F4','bitwarden':'175DDC','googledrive':'4285F4','astro':'BC52EE','raycast':'FF6363','linear':'5E6AD2','reddit':'FF4500','stackoverflow':'F58025','1password':'3B66BC','calendly':'006BFF','todoist':'E44332','brave':'FB542B','loom':'625DF5','docker':'2496ED','kubernetes':'326CE5','npm':'CB3837','supabase':'3FCF8E','firebase':'DD2C00','mistralai':'FA520F','tailwindcss':'06B6D4','airbnb':'FF5A5F','amazon':'FF9900','uber':'000000','paypal':'003087','trello':'0052CC','asana':'F06A6A','dropbox':'0061FF','evernote':'00A82D','pinterest':'BD081C','tinder':'FF6B6B','twitch':'9146FF','steam':'000000','playstation':'0070D1','medium':'000000','substack':'FF6719','producthunt':'DA552F','wordpress':'21759B','shopify':'7AB55C','gumroad':'FF90E8','zapier':'FF4F00','framer':'0055FF','webflow':'146EF5','miro':'FFD02F','google':'4285F4','googlemaps':'4285F4','googlephotos':'4285F4','duckduckgo':'DE5833','grammarly':'15C39A','khanacademy':'14BF96','coursera':'0056D2','udemy':'A435F0','audible':'F8991C','goodreads':'372213','kindle':'000000','strava':'FC4C02','headspace':'F47D31','calm':'4A90E2','revolut':'000000','wise':'9FE870','cashapp':'00C244','venmo':'008CFF','robinhood':'CCFF00','coinbase':'0052FF','binance':'F0B90B','ebay':'E53238','etsy':'F16521','fiverr':'1DBF73','upwork':'6FDA44','indeed':'003A9B','glassdoor':'0CAA41','tripadvisor':'34E0A1','booking':'005AA7','ubereats':'06C167','doordash':'FF3008','lyft':'FF00BF'}
ALIAS={'googlegemini':'gemini','mistralai':'mistral','tailwindcss':'tailwindcss'}
def _p(name):
    name=ALIAS.get(name,name)
    for d in (REPO,SI):
        f=f'{d}/{name}.svg'
        if os.path.exists(f): return f
    return None
def has(name): return _p(name) is not None
def svg(name): return _p(name)
def w(key,text):
    f=f'{CACHE}/{key}.svg'; open(f,'w').write(text); return f
