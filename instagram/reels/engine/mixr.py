"""Batch mixer (Nov 9, 2026): python mixr.py <reel_dir> <vo.wav> <bed.mp3> <bed_offset_s>
Reads DUR, SCN (whoosh at each cut), marks(...) times (pop at each highlight) and endAt (chime) from reel.js,
lays a CC0 bed at 0.16 ducked under the voice, muxes with silent.mp4 -> muxed.mp4. Then run master.py muxed.mp4 out.mp4 vo, then check.py."""
import sys, re, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng import *
def mixr(d, vo, bed, off):
    s=open(d+'/reel.js').read()
    D=float(re.search(r'const DUR=([\d.]+)',s).group(1))
    scn=[float(x) for x in re.search(r'const SCN=\[([^\]]*)\]',s).group(1).split(',')][1:]
    pops=sorted({float(x) for g in re.findall(r"marks\('\w+',t,\[([^\]]*)\]",s) for x in g.split(',') if float(x)<90})
    end=float(re.search(r'endAt\(t,([\d.]+)\)',s).group(1))
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(off),'-t',str(D),'-stream_loop','-1','-i',bed,'-af',f'afade=t=in:d=0.6,afade=t=out:st={D-1.8}:d=1.8,volume=0.16','-ar','48000','-ac','1',d+'/bed.wav'],check=True)
    m=Mix(D); m.add_file(vo,0.0,1.0)
    for t in scn: m.add(t-0.08, sfx_whoosh(0.32, seed=int(t*10)), 0.18)
    for t in pops: m.add(t, sfx_pop(760,420,0.06), 0.13)
    m.add(end, sfx_chime(), 0.18); m.save(d+'/vosfx.wav')
    subprocess.run(['ffmpeg','-y','-v','error','-i',d+'/bed.wav','-i',d+'/vosfx.wav','-filter_complex',
     '[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=mono[b];[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=mono,asplit[sc][v];[b][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[bd];[bd][v]amix=inputs=2:duration=longest:normalize=0[out]','-map','[out]','-ar','48000',d+'/mix.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',d+'/silent.mp4','-i',d+'/mix.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',d+'/muxed.mp4'],check=True)
if __name__=='__main__': mixr(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]))
