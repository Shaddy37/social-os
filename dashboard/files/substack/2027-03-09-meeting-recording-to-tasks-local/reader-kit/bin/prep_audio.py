#!/usr/bin/env python3
"""Turn any recording (Zoom/Meet/Teams .mp4, phone .m4a, .mp3, .wav) into the 16 kHz mono WAV every Whisper engine likes.
Usage: python3 bin/prep_audio.py meeting.mp4 [out.wav]   Needs ffmpeg on PATH. Nothing is uploaded."""
import shutil, subprocess, sys, pathlib
def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix('.16k.wav')
    if not src.exists(): sys.exit(f'No such file: {src}')
    if not shutil.which('ffmpeg'): sys.exit('ffmpeg is not installed. macOS: brew install ffmpeg. Windows: winget install Gyan.FFmpeg. Ubuntu: sudo apt install ffmpeg')
    r = subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(src), '-vn', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', str(out)])
    if r.returncode: sys.exit('ffmpeg failed: is this an audio or video file?')
    print(f'Wrote {out}')
if __name__ == '__main__': main()
