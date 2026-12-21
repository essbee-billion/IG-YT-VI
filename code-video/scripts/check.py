"""Check a render.py output directory and decode a contact sheet from the MP4."""
import json, subprocess, sys, math
from pathlib import Path
from fractions import Fraction
from PIL import Image
from io import BytesIO
root=Path(sys.argv[1])
movie=root/'video.mp4'
plan=json.loads((root/'timeline.json').read_text(encoding='utf8'))
def get(*args):
    return subprocess.check_output(args)
streams=json.loads(get('ffprobe','-v','error','-show_streams','-of','json',movie))['streams']
v,a=[next(s for s in streams if s['codec_type']==kind) for kind in ['video','audio']]
fps=plan['fps']
n=plan['shots'][-1]['stop']
fail=[]
def check(ok,what):
    if not ok: fail.append(what)
check(Fraction(v['avg_frame_rate'])==fps and int(v['nb_frames'])==n,'cadence or frame count')
check(v['codec_name']=='h264' and v['pix_fmt']=='yuv420p','video codec or pixel format')
check(a['codec_name']=='aac' and a['sample_rate']=='48000','audio codec or rate')
check((v['width'],v['height'])==(plan['width'],plan['height']),'size')
for s in (v,a):
    check(abs(float(s['duration'])-n/fps)<.06 and abs(float(s['start_time']))<.06,'stream timing')
proc=subprocess.run(['ffmpeg','-nostats','-xerror','-i',movie,'-af','loudnorm=print_format=json',
                     '-f','null','-'],stderr=subprocess.PIPE,text=True)
if proc.returncode: sys.exit(proc.stderr[-1000:])
m=json.JSONDecoder().raw_decode(proc.stderr[proc.stderr.rindex('{'):])[0]
print(n,'frames,',round(n/fps,3),'s,',m['input_i'],'LUFS,',m['input_tp'],'dBTP')
check(-18<=float(m['input_i'])<=-14 and float(m['input_tp'])<=-1,'web mix target')
shots=plan['shots']
check(len((root/'captions.srt').read_text(encoding='utf8').strip().split('\n\n'))==len(shots),'cue count')
points=[0]+[round(s['first']+.7*(s['stop']-1-s['first'])) for s in shots]+[n-1]
if len(points)>32: points=[points[round(i*(len(points)-1)/31)] for i in range(32)]
w,h=360,round(360*v['height']/v['width'])
sheet=Image.new('RGB',(2*w,math.ceil(len(points)/2)*h),'#888888')
for i,f in enumerate(points):
    b=get('ffmpeg','-v','error','-ss',str(f/fps),'-i',movie,'-frames:v','1','-vf',f'scale={w}:{h}',
          '-c:v','png','-f','image2pipe','-')
    sheet.paste(Image.open(BytesIO(b)),(i%2*w,i//2*h))
sheet.save(root/'review.jpg',quality=93)
if fail: sys.exit('Review failed: '+', '.join(fail))
print('Technical checks passed. Review review.jpg and play the MP4 with captions.')
