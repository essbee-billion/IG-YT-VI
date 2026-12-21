"""Run with Python 3.10–3.13 in the production directory."""
import argparse, hashlib, os, pathlib, shutil, subprocess, sys, urllib.request, venv
P = pathlib.Path
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--system', action='store_true', help='Install missing system packages via apt or Homebrew')
p.add_argument('--piper', action='store_true', help='Install Piper with the LJ Speech voice instead of Kokoro')
p.add_argument('--lite', action='store_true', help='Use FFmpeg flite or espeak-ng instead of neural speech')
p.add_argument('--with-blender', action='store_true')
args = p.parse_args()
if not (3,10) <= sys.version_info[:2] < (3,14):
    sys.exit('Use Python 3.10–3.13 with venv, preferably 3.12.')
def run(*cmd):
    print('+',*cmd,flush=True)
    subprocess.run(cmd,check=True)
def has(cmd,kind,item):
    return shutil.which(cmd) and item in subprocess.check_output([cmd,'-hide_banner',kind],text=True)
def flite():
    return has('ffmpeg','-filters',' flite ')
def missing():
    packages = []
    if not (shutil.which('ffprobe') and has('ffmpeg','-encoders',' libx264 ')):
        packages.append('ffmpeg')
    if args.lite and not (flite() or shutil.which('espeak-ng')):
        packages.append('espeak-ng')
    if args.with_blender and not shutil.which('blender'):
        packages.append('blender')
    return packages
deps = missing()
if deps and args.system:
    if shutil.which('apt-get'):
        root = [] if os.geteuid()==0 else ['sudo']
        run(*root,'apt-get','update')
        run(*root,'apt-get','install','-y',*deps)
    elif shutil.which('brew'):
        run('brew','install',*deps)
if missing():
    sys.exit('Install on PATH (or use --system on apt/brew): '+', '.join(missing())+'; FFmpeg must include libx264.')
root=P('.video-env')
py=root/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
if not py.exists():
    venv.create(root,with_pip=True)
run(py,'-m','pip','install','--only-binary=:all:','Pillow==12.2.0',*([] if args.lite else ['piper-tts==1.9.2' if args.piper else 'kokoro-onnx==0.6.1']))
if not args.lite:
    if args.piper:
        base='https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ljspeech/medium/'
        files={'en_US-ljspeech-medium.onnx':'6f52a751e2349abe7a76735eb09dc1875298c77ea2342ffd2fef79ff81b87f22',
               'en_US-ljspeech-medium.onnx.json':'141d612cc0a95ed7efc1ca936b845c2364967f2e9217c5dbfcf69fc4d6c65860'}
    else:
        base='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/'
        files={'kokoro-v1.0.onnx':'beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a',
               'voices-v1.0.bin':'bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d'}
    for name,digest in files.items():
        f=root/name
        if f.exists() and hashlib.sha256(f.read_bytes()).hexdigest()==digest:
            continue
        tmp=f.with_suffix(f.suffix+'.part')
        with urllib.request.urlopen(base+f.name,timeout=120) as resp, tmp.open('wb') as dest:
            shutil.copyfileobj(resp,dest)
        if hashlib.sha256(tmp.read_bytes()).hexdigest()!=digest:
            sys.exit('Voice checksum changed. Inspect upstream or use --lite.')
        tmp.replace(f)
run(py,'-m','pip','check')
with open(root/'versions.txt','w') as out:
    subprocess.run([py,'-m','pip','freeze'],stdout=out,check=True)
print('Ready:',py,'(pass --lite to render.py)' if args.lite else '')
