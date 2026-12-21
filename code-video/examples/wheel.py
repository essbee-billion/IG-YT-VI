"""Original 16:9 diagram. Angles are clockwise from noon."""
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from math import radians, sin, cos

ink='#132c40'
paper='#fff5df'
blue='#2665be'
rust='#c23d1e'
soft='#b4c0be'
@lru_cache(None)
def font(size,face):
    try: return ImageFont.truetype('DejaVu'+face+'.ttf',size)
    except OSError: return ImageFont.load_default(size)
def ease(p):
    u=max(0,min(1,p))
    return u*u*(3-2*u)
def draw(shot,t,u,w,h):
    s=shot['id']
    k=w/1600
    img=Image.new('RGB',(w,h),paper)
    d=ImageDraw.Draw(img)
    def xy(x,y):return (round(k*x),round(k*y))
    def stroke(pts,c,width):
        d.line([xy(*pt) for pt in pts],c,max(1,round(width*k)),joint='curve')
    def label(x,y,txt,size,c=ink,face='Sans-Bold',anchor='lm'):
        d.text(xy(x,y),txt,font=font(round(k*size),face),fill=c,anchor=anchor)
    cx,cy=1130,436
    def point(angle,r):
        a=radians(angle)
        return cx+sin(a)*r,cy-cos(a)*r
    def disk(r,c):
        d.ellipse([xy(cx-r,cy-r),xy(cx+r,cy+r)],fill=c)
    def path(a,b,r,c,weight):
        stroke([point(a+(b-a)*i/100,r) for i in range(101)],c,weight)
    def arrow(a,b,r,c):
        path(a,b,r,c,7)
        tip=point(b,r)
        z=b-3 if b>a else b+3
        d.polygon([xy(*p) for p in [tip,point(z,r-14),point(z,r+14)]],fill=c)
    stage,title,note={
      'paradox':('01','Going|backward?','THE WAGON-WHEEL EFFECT'),
      'spacing':('02','Eight|spokes','ONE FULL TURN'),
      'spacing2':('02','45° apart','360°  /  8  =  45°'),
      'track':('03','Track one|spoke','FRAME  A'),
      'turn':('03','40° forward','FRAME  A   TO   FRAME  B'),
      'erase':('04','Remove|the mark','FRAME  B'),
      'match':('04','5° back','40°  −  45°  =  −5°'),
      'replay':('05','Forward|in reality.','BACKWARD ON CAMERA')
    }[s]
    label(100,85,'MOTION  STUDIES     /     '+stage,23,blue,'SansMono-Bold')
    stroke([(100,135),(690,135)],ink,2)
    lines=title.split('|')
    for i,line in enumerate(lines):
        label(95,390+(i-(len(lines)-1)/2)*106,line,85 if len(line)>9 else 99,ink,'Serif-Bold')
    stroke([(103,580),(160,580)],rust,7)
    label(103,640,note,31 if '°' in note else 25,rust,'SansMono-Bold')
    a=0
    if s in ('paradox','replay'): a=40*int(t*15) % 360  # sample actual forward motion on twos
    if s=='turn': a=40*ease((u-.18)/.52)
    if s in ('erase','match'): a=40
    for z in range(0,360,5):
        stroke([point(z,334),point(z,352 if z%45==0 else 342)],ink if z%45==0 else soft,3)
    disk(313,ink)
    disk(287,paper)
    disk(281,blue)
    disk(275,paper)
    for i in range(8):
        z=a+45*i
        mark=i==0 and (s in ('track','turn') or (s=='erase' and u<.45))
        c=rust if mark else ink
        stroke([point(z,20),point(z,278)],c,21)
        if mark:
            x,y=point(z,242)
            d.ellipse([xy(x-23,y-23),xy(x+23,y+23)],fill=c)
            d.ellipse([xy(x-9,y-9),xy(x+9,y+9)],fill=paper)
        if s=='spacing' and u*11>i:
            label(*point(z+22.5,211),str(i+1),39,blue,'SansMono-Bold','mm')
    disk(58,ink)
    disk(39,paper)
    disk(24,blue)
    if s in ('replay','paradox'): arrow(23,-23,370,rust)
    if s=='spacing2':
        path(0,45*ease(u*2.6),184,rust,10)
        label(*point(22.5,223),'45°',29,rust,'Sans-Bold','mm')
    if s=='turn' and a>3:
        stroke([point(0,70),point(0,274)],soft,5)
        arrow(0,a,365,rust)
    if s=='match':
        stroke([point(0,70),point(0,274)],blue,5)
        path(355,360,365,rust,10)
        stroke([point(-2.5,366),(985,62),(885,62)],rust,3)
        label(808,62,'5°',38,rust)
    return img
