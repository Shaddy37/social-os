#!/usr/bin/env python3
"""Transcribe a meeting on your own machine. Writes transcript.json (segments with start/end seconds) and transcript.md ([mm:ss] lines).
Backends:
  faster-whisper (default):  pip install faster-whisper     GPU or CPU, int8 on CPU
  whisper.cpp:               install whisper-cli and a ggml model, then --backend whispercpp --model /path/ggml-small.en.bin
Usage: python3 bin/transcribe.py meeting.16k.wav [--model small] [--language en] [--offline] [--out folder]
--offline sets HF_HUB_OFFLINE=1 so nothing is fetched (download the model once first, with the network on)."""
import argparse, json, os, pathlib, shutil, subprocess, sys

def ts(sec):
    sec = int(round(sec)); h, r = divmod(sec, 3600); m, s = divmod(r, 60)
    return f'{h:d}:{m:02d}:{s:02d}' if h else f'{m:02d}:{s:02d}'

def write(segments, out, source, backend, model):
    out.mkdir(parents=True, exist_ok=True)
    clean = [{'start': round(float(s['start']), 2), 'end': round(float(s['end']), 2), 'text': s['text'].strip(), **({'speaker': s['speaker']} if s.get('speaker') else {})} for s in segments if s['text'].strip()]
    (out / 'transcript.json').write_text(json.dumps({'source': str(source), 'backend': backend, 'model': model, 'segments': clean}, ensure_ascii=False, indent=1), encoding='utf-8')
    lines = [f"[{ts(s['start'])}] " + (f"{s['speaker']}: " if s.get('speaker') else '') + s['text'] for s in clean]
    (out / 'transcript.md').write_text('# Transcript\n\n' + '\n'.join(lines) + '\n', encoding='utf-8')
    return clean

def run_faster_whisper(path, model, language):
    try: from faster_whisper import WhisperModel
    except ImportError: sys.exit('faster-whisper is not installed: pip install faster-whisper   (or use --backend whispercpp)')
    try:
        import torch; device = 'cuda' if torch.cuda.is_available() else 'cpu'
    except Exception: device = 'cpu'
    m = WhisperModel(model, device=device, compute_type='float16' if device == 'cuda' else 'int8')
    segs, info = m.transcribe(str(path), language=language, vad_filter=True, beam_size=5)
    return [{'start': s.start, 'end': s.end, 'text': s.text} for s in segs]

def run_whispercpp(path, model, language):
    exe = shutil.which('whisper-cli') or shutil.which('whisper-cpp') or shutil.which('main')
    if not exe: sys.exit('whisper-cli not found. Build whisper.cpp or brew install whisper-cpp, then pass --model /path/to/ggml-model.bin')
    if not pathlib.Path(model).exists(): sys.exit('For whisper.cpp, --model must be the path to a ggml .bin model file')
    base = pathlib.Path(path).with_suffix('')
    r = subprocess.run([exe, '-m', model, '-f', str(path), '-l', language or 'auto', '-oj', '-of', str(base)], capture_output=True, text=True)
    if r.returncode: sys.exit('whisper.cpp failed:\n' + r.stderr[-800:])
    data = json.loads(pathlib.Path(str(base) + '.json').read_text(encoding='utf-8'))
    return [{'start': x['offsets']['from'] / 1000, 'end': x['offsets']['to'] / 1000, 'text': x['text']} for x in data.get('transcription', [])]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('audio'); ap.add_argument('--backend', default='faster-whisper', choices=['faster-whisper', 'whispercpp'])
    ap.add_argument('--model', default='small'); ap.add_argument('--language', default=None); ap.add_argument('--offline', action='store_true'); ap.add_argument('--out', default=None)
    a = ap.parse_args()
    if a.offline: os.environ['HF_HUB_OFFLINE'] = '1'
    src = pathlib.Path(a.audio); out = pathlib.Path(a.out) if a.out else src.parent / (src.stem.replace('.16k', '') + '-transcript')
    fake = os.environ.get('MEETING_KIT_FAKE_SEGMENTS')  # tests only
    if fake: segs = json.loads(pathlib.Path(fake).read_text(encoding='utf-8')); backend = 'fake'
    elif a.backend == 'whispercpp': segs = run_whispercpp(src, a.model, a.language); backend = 'whisper.cpp'
    else: segs = run_faster_whisper(src, a.model, a.language); backend = 'faster-whisper'
    clean = write(segs, out, src, backend, a.model)
    print(f'{len(clean)} segments, {ts(clean[-1]["end"]) if clean else "00:00"} of speech. Wrote {out}/transcript.json and transcript.md')
if __name__ == '__main__': main()
