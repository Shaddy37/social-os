"""Gemini 3.8 TTS on GitHub (Nov 9, 2026). Needs the GEMINI_API_KEY repo secret (AI Studio key). Reads jobs/tts.json:
  {"reel": "mirofish", "voice": "Puck", "models": ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"],
   "parts": [{"style": "...", "text": "... <short pause> ..."}]}
Each part is one turn with its own style (hook, body, CTA). Inline <tags> are vocal events, /IPA/ fixes names.
Writes /tmp/tts/<reel>_vo.wav (24 kHz mono). Tries each model in order, so a quota or access error falls back."""
import base64, json, os, sys, urllib.request, urllib.error
key = os.environ.get('GEMINI_API_KEY', '')
if not key: print('NO GEMINI_API_KEY secret yet'); sys.exit(0)
job = json.load(open('jobs/tts.json')); os.makedirs('/tmp/tts', exist_ok=True)
content = [{'type': 'text', 'text': p['text'], 'annotations': [{'type': 'speech_metadata', 'style': p['style']}]} for p in job['parts']]
for model in job.get('models', ['gemini-3.8-flash-tts']):
    body = {'model': model, 'input': [{'type': 'user_input', 'content': content}], 'response_format': {'type': 'audio'},
            'generation_config': {'speech_config': [{'voice': job.get('voice', 'Puck')}]}}
    req = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions', data=json.dumps(body).encode(),
                                 headers={'x-goog-api-key': key, 'Content-Type': 'application/json'})
    try: r = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e: print('FAIL', model, e.code, e.read()[:300].decode('utf-8', 'ignore')); continue
    except Exception as e: print('FAIL', model, e); continue
    auds = [c['data'] for s in r.get('steps', []) if s.get('type') == 'model_output' for c in s.get('content', []) if c.get('type') == 'audio']
    if not auds: print('NO AUDIO', model, json.dumps(r)[:300]); continue
    out = f"/tmp/tts/{job['reel']}_vo.wav"; open(out, 'wb').write(base64.b64decode(auds[-1]))
    print('VOICE OK', model, out, os.path.getsize(out), 'bytes'); break
