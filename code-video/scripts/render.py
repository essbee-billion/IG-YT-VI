"""Build narration, an edit list and captions. Stream a trusted Python scene to FFmpeg."""
import argparse, importlib.util, json, math, shutil, subprocess, sys, textwrap, wave
from pathlib import Path
from PIL import Image

def stamp(sec):
    m,ms=divmod(round(sec*1000),1000)
    m,s=divmod(m,60)
    h,m=divmod(m,60)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def run(*cmd,**kw):
    return subprocess.run(cmd,check=True,**kw)

def narrate(args,shots,fps,out,data):
    voice=None
    if not args.lite and any('wav' not in s for s in shots):
        if args.voice:
            from piper_tts import PiperVoice
            voice=PiperVoice.load(str(args.voice))
        else:
            import numpy as np
            from kokoro_onnx import Kokoro
            model=Path(sys.prefix)
            voice=Kokoro(str(model/'kokoro-v1.0.onnx'),str(model/'voices-v1.0.bin'))
            speaker=args.speaker or data.get('speaker','af_heart')
            data['speaker']=speaker
            data['language']=data.get('language','en-us')
    engine='espeak-ng' if shutil.which('espeak-ng') else 'flite'
    end=0
    cues=[]
    with wave.open(str(out/'voice.wav'),'wb') as master:
        master.setparams((1,2,48000,0,'NONE','NONE'))
        for n,shot in enumerate(shots,1):
            line=shot['say'].strip()
            if not line:
                raise ValueError('Empty line '+str(n))
            f=out/f'{n:03}.wav'
            if 'wav' in shot:
                f=args.plan.parent/shot['wav']
            elif voice and not args.voice:
                speed=shot.get('speed',data.get('speed',1.0))
                samples,rate=voice.create(line,voice=speaker,speed=speed,lang=data['language'])
                if not np.isfinite(samples).all() or np.max(np.abs(samples)) < 0.001:
                    raise ValueError(f'Invalid take {n}')
                gain=min(30000,31000/np.max(np.abs(samples)))
                with wave.open(str(f),'wb') as w:
                    w.setparams((1,2,rate,0,'NONE','NONE'))
                    w.writeframes((samples*gain).astype('<i2').tobytes())
            elif voice:
                with wave.open(str(f),'wb') as w:
                    voice.synthesize_wav(line,w)
            elif engine=='espeak-ng':
                run(engine,'-v','en-us','-s','155','-w',f,'--stdin',input=line.encode())
            else:
                (out/'speech.txt').write_text(line,encoding='utf8')
                run('ffmpeg','-loglevel','error','-y','-f','lavfi','-i',
                    'flite=textfile=speech.txt:voice=slt',f.name,cwd=out)
            pcm=run('ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','s16le','-',
                    stdout=subprocess.PIPE).stdout
            seconds=len(pcm)/96000
            if seconds<0.1: raise ValueError('Short WAV '+str(n))
            start=end
            lead=round(48000*shot.get('lead',.08))
            tail=round(48000*shot.get('tail',.55 if n==len(shots) else .16))
            if min(lead,tail)<0: raise ValueError('Negative pause')
            end=start+math.ceil((lead+len(pcm)//2+tail)*fps/48000)
            shot.update(first=start,stop=end,seconds=seconds)
            master.writeframes(bytes(2*lead)+pcm+bytes(2*((end-start)*48000//fps-lead)-len(pcm)))
            caption=shot.get('caption',line)
            lines=caption.splitlines() if '\n' in caption else textwrap.wrap(
                caption,width=args.columns,break_long_words=False,break_on_hyphens=False)
            if len(lines)>2 or len(caption)/seconds>19 or seconds>7:
                print('Review caption speed/length:',n,caption)
            t=start/fps+lead/48000
            cues.append(f'{n}\n{stamp(t)} --> {stamp(t+seconds)}\n'+'\n'.join(lines))
    (out/'captions.srt').write_text('\n\n'.join(cues)+'\n',encoding='utf8')
    (out/'transcript.txt').write_text('\n'.join(s.get('caption',s['say']) for s in shots),encoding='utf8')
    # Measure the complete program, then use a fixed gain where headroom permits.
    target='loudnorm=I=-16:TP=-2:LRA=11'
    stats=run('ffmpeg','-hide_banner','-i',out/'voice.wav','-af',target+':print_format=json',
              '-f','null','-',stderr=subprocess.PIPE,text=True).stderr
    m=json.JSONDecoder().raw_decode(stats[stats.rindex('{'):])[0]
    if not math.isfinite(float(m['input_i'])): raise ValueError('Silent narration')
    filt=target+':linear=true'+''.join(f':measured_{k}='+m['input_'+k] for k in ('i','tp','lra','thresh'))
    filt+=':offset='+m['target_offset']
    run('ffmpeg','-v','error','-y','-i',out/'voice.wav','-af',filt,'-ar','48000',out/'mix.wav')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('plan',type=Path)
    p.add_argument('scene',type=Path,nargs='?')
    p.add_argument('--out',type=Path,required=True,help='New output directory')
    p.add_argument('--lite',action='store_true')
    p.add_argument('--voice',type=Path,help='Optional Piper model path')
    p.add_argument('--speaker',help='Kokoro voice name, overrides plan speaker')
    p.add_argument('--columns',type=int,default=38)
    p.add_argument('--draft',action='store_true')
    p.add_argument('--reuse',type=Path,help='Reuse numbered WAVs from a previous render of the same lines')
    a=p.parse_args()
    data=json.loads(a.plan.read_text(encoding='utf8'))
    w,h,fps,shots=(data[k] for k in ('width','height','fps','shots'))
    if fps not in (24,25,30,48,50,60) or not shots or min(w,h)<2 or w%2 or h%2:
        p.error('Need shots, positive even size and supported integer fps')
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    if a.reuse:
        for i,s in enumerate(shots,1):
            s.setdefault('wav',str((a.reuse/f'{i:03}.wav').resolve()))
    narrate(a,shots,fps,out,data)
    (out/'timeline.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    if not a.scene: return
    spec=importlib.util.spec_from_file_location('scene',a.scene)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if a.draft: w,h=max(2,w//4*2),max(2,h//4*2)
    (out/'timeline.json').write_text(json.dumps(dict(data,width=w,height=h),indent=2),encoding='utf8')
    cmd=['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}',
         '-framerate',str(fps),'-i','-','-i',out/'mix.wav','-vf',
         'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709',
         '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset',
         'veryfast' if a.draft else 'medium','-crf','24' if a.draft else '17',
         '-c:a','aac','-b:a','160k','-movflags','+faststart',out/'video.mp4']
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i,s in enumerate(shots,1):
            count=s['stop']-s['first']
            for j in range(count):
                frame=mod.draw(s,j/fps,j/max(count-1,1),w,h)
                if frame.size!=(w,h) or frame.mode!='RGB': raise ValueError('Expected RGB at output size')
                if j==int(.70*count): frame.save(out/f'shot-{i:03}.png')
                proc.stdin.write(frame.tobytes())
    if proc.returncode: sys.exit(proc.returncode)
    print(out/'video.mp4')

if __name__=='__main__': main()
