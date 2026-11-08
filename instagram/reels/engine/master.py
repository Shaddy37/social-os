"""Final sound master. Run: python instagram/reels/engine/master.py <in.mp4> <out.mp4> vo|text
vo   = voiceover reel: -16 LUFS, true peak -1.5 dB (the Instagram/Reels norm, voice on top)
text = text-only reel: -24 LUFS, the built-in clicks stay quiet under the Instagram music Shadab adds"""
import sys, subprocess
src, dst, kind = sys.argv[1], sys.argv[2], sys.argv[3]
I, TP, BR = ('-16', '-1.5', '192k') if kind == 'vo' else ('-24', '-3', '160k')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-c:v', 'copy', '-af', f'loudnorm=I={I}:TP={TP}:LRA=11',
                '-ar', '48000', '-c:a', 'aac', '-b:a', BR, '-movflags', '+faststart', dst], check=True)
print('mastered', dst)
