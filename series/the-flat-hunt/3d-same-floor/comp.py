import sys,os,math,subprocess,glob,bisect as bs,json
sys.path.insert(0,'/home/claude/repo/ig-kit'); sys.path.insert(0,'/home/claude/r3d'); import reel,render as r,sides,datetime
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
from scipy.io import wavfile
FPS=24; W,H=1080,1920; TOT=27.2; CUT=[3.5,8.6,12.2,15.2,20.0]; END=24.2; DIR='f80'; OUT='same-floor-which-side-final.mp4'
OR=(255,122,26); BLUE=(125,200,245); GREY=(52,78,104)
HR={k:v[0] for k,v in sides.hours(datetime.date(2026,12,21)).items()}; HN={k:round(v) for k,v in HR.items()}
FR=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(DIR+'/*.jpg')); CA={}
def load(i):
    if i not in CA:
        if len(CA)>8: CA.clear()
        CA[i]=cv2.resize(cv2.imread(f'{DIR}/{i:04d}.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
    return CA[i]
def push(b,z,c=(540,900)): return cv2.warpAffine(b,cv2.getRotationMatrix2D(c,0,z),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
ease=lambda u:max(0,min(1,u))**2*(3-2*max(0,min(1,u)))
def base(t):
    f=round(t*FPS)
    if t<3.5: return push(load(FR[max(0,bs.bisect_right(FR,min(f,43))-1)]),1+.035*ease((t-1.8)/1.7))
    if t>=20: return push(load(492),1+.02*(t-20)/4.2,(540,1000))
    lo=round(max(c for c in CUT if t>=c-1e-6)*24); hi=round(min([c for c in CUT if c>t+1e-6]+[20.])*24)
    j=max(0,bs.bisect_right(FR,f)-1); a=FR[j]
    if a!=f and j+1<len(FR) and FR[j+1]<hi and FR[j+1]-a<=2: return cv2.addWeighted(load(a),.5,load(FR[j+1]),.5,0)
    return load(max(a,lo if lo in FR else a))
def arr(im): a=np.asarray(im).astype(np.float32); return a[...,2::-1].copy(),a[...,3:]/255
def put(b,o,a):
    if a<=0: return b
    c,m=o; m=m*a; return np.clip(b*(1-m)+c*m,0,255).astype(np.uint8)
fade=lambda t,a,b,d=.2:max(0,min(1,(t-a)/d,(b-t)/d))
def cap(l,cy,s,sub=None,col=None,chip=None):
    o=reel.EMER; reel.EMER=col or o; c={"lines":l,"size":s}
    if sub: c["sub"]=sub
    if chip: c["chip"]=chip
    x=arr(reel.caption(c,cy)); reel.EMER=o; return x
SCR=arr(reel.scrim(330,470,235)); HOOK=cap(["Same floor.","**One side gets no sun.**"],470,84,"21 December, Noida"); GOLD=(255,190,70)
SC=arr(reel.scrim(470,420,225))
CP=[(3.75,8.45,cap(["East:","**morning only.**"],380,96,"21 December, Noida",GOLD)),(8.75,12.05,cap(["North:","**no direct sun.**"],380,96,"All day, 21 December",BLUE)),
    (12.35,15.05,cap(["West:","**afternoon only.**"],380,96,"21 December, Noida",GOLD)),(15.4,19.85,cap(["South:","**sun most of the day.**"],380,90,"21 December, Noida",GOLD))]
SAY=[(6.75,7.95,'Dhoop','Hey. Come back.',0,(60,-250)),(9.8,11.2,'Chhaya','Wrong side, Dhoop.',1,(150,-260)),(13.1,14.3,'Dhoop','Too early?',0,(150,-230)),(17.65,19.75,'Dhoop',"I'm not moving.",0,(170,-230))]
def pos():
    try: return {int(k):v for k,v in json.load(open(f'pos_{DIR}.json')).items()}
    except Exception: return {}
PO=pos(); BB={}
def bubble(i):
    if i not in BB:
        a,b,who,tx,w,off=SAY[i]; k=min(PO,key=lambda f:abs(f-round((a+.35)*24))); x,y=PO[k][w]; im=Image.new('RGBA',(W,H))
        bx=max(300,min(770,x+off[0])); r.bubble(im,who,tx,(x,y-8),(bx,y+off[1]),54); BB[i]=(im,(x,y))
    return BB[i]
def say(b,t):
    for i,(a,e,*_) in enumerate(SAY):
        if a<=t<e:
            im,(x,y)=bubble(i); u=(t-a)/.3; s=1 if u>=1 else 1+ (2.2*(u-1)**3+1.2*(u-1)**2)     # pops from its tail, small overshoot
            s=max(.05,s); m=Image.Transform.AFFINE; q=im if abs(s-1)<1e-3 else im.transform((W,H),m,(1/s,0,x-x/s,0,1/s,y-y/s),Image.BICUBIC); b=put(b,arr(q),min(1,(t-a)/.08,(e-t)/.12))
    return b
B=lambda s:r.F("ExtraBold",s); SB=lambda s:r.F("SemiBold",s)
P0=None
def info(t):
    S2=2; im=Image.new('RGBA',(W*S2,H*S2)); d=ImageDraw.Draw(im); cx,cy,h=540,870,PLATE; q=lambda *v:[x*S2 for x in v]; g=ease((t-20.7)/1.1); T=lambda x,y,s,f,c,a:d.text((x*S2,y*S2),s,font=f,fill=c,anchor=a)
    U=40.; w=74                                     # pixels per hour, bar width
    for k,(dx,dy) in dict(North=(0,-1),East=(1,0),South=(0,1),West=(-1,0)).items():
        L=U*HR[k]*g; o=h+16; col=OR if HR[k]>0 else GREY; x0,y0=cx+dx*o,cy+dy*o
        if L>2: x1,y1=x0+dx*L,y0+dy*L; d.rounded_rectangle(q(min(x0,x1)-(w/2 if dy else 0),min(y0,y1)-(w/2 if dx else 0),max(x0,x1)+(w/2 if dy else 0),max(y0,y1)+(w/2 if dx else 0)),16*S2,fill=OR)
        n=HN[k]*g; s=f"{n:.0f} h"
        if k=='North': T(cx,cy-o-96,"NORTH",SB(40*S2),r.ONNAVY,'mm'); T(cx,cy-o-38,"0 h",B(72*S2),BLUE,'mm')
        if k=='South': T(cx+62,y0+U*HR[k]*.5-34,"SOUTH",SB(40*S2),r.ONNAVY,'lm'); T(cx+62,y0+U*HR[k]*.5+26,s,B(84*S2),r.WHITE,'lm')
        if k in('East','West'): X=x0+dx*U*HR[k]*.5; T(X,cy-w/2-84,k.upper(),SB(40*S2),r.ONNAVY,'mm'); T(X,cy+w/2+48,s,B(72*S2),r.WHITE,'mm')
    T(60,1640,"Open on all four sides. A tower in front",SB(30*S2),r.ONNAVY,'lm'); T(60,1680,"can take some of this sun.",SB(30*S2),r.ONNAVY,'lm')
    return arr(im.resize((W,H),Image.LANCZOS))
PLATE=240
def top(t):
    p=load(492); s=PLATE/PX; b=cv2.warpAffine(p,np.float32([[s,0,540-s*TX],[0,s,870-s*TY]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    m=MASK; n=np.full_like(b,0); n[:]=(51,31,11); return np.clip(b*1.16*m+n*(1-m),0,255).astype(np.uint8)
TX,TY,PX=540,960,1; MASK=None
def prep():
    global PX,MASK
    PX=8.1/(2*100*18/50)*1920*100/(100-0)              # half width of the floor in pixels, from the lens
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); e=PLATE+6; d.rounded_rectangle([540-e,870-e,540+e,870+e],20,fill=255); MASK=(np.asarray(im.filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)/255)[...,None]
prep()
TT=cap(["Same floor. **Four sides.**"],300,76,"Hours of direct sun on 21 December, Noida",GOLD)
e={"title":["Ask which side.","**Then check the sun.**"],"cta":"Free sun report during pre-launch","cities":"NOIDA · GURUGRAM","url":"apartmentiq.in","footnote":["Scenes are illustrative. Hours are for an open wall,","21 December, clear sky, rounded."]}
ENDC=cv2.cvtColor(np.asarray(reel.end_card(e)),cv2.COLOR_RGB2BGR)
def frame(t):
    if t>=END: a=min(1,(t-END)/.3); return cv2.addWeighted(frame(END-.001),1-a,ENDC,a,0) if a<1 else ENDC
    if t>=20: b=top(t); b=put(b,TT,fade(t,20.15,99)); return put(b,info(t),min(1,(t-20)/.3))
    b=base(t)
    if t<3.5: k=fade(t,1.0,3.5); b=put(b,SC,k); return put(b,HOOK,k)
    b=put(b,SCR,1)
    for a,z,c in CP: b=put(b,c,fade(t,a,z))
    return say(b,t)
def sound():
    sec=[("build",3.5),("build",5.1),("warm",3.6),("build",3.0),("bright",4.8),("warm",4.2)]
    reel.music([{"mood":m,"frames":round(d*24)} for m,d in sec],TOT-END,'m0.wav'); sr,a=wavfile.read('m0.wav'); a=a.astype(np.float64)/32768*.62; t=lambda d:np.arange(int(d*sr))/sr
    def add(s,at,g): i=int(at*sr); n=min(len(s),len(a)-i); a[i:i+n]+=g*s[:n,None]
    land=lambda:np.sin(2*np.pi*np.cumsum(60+70*np.exp(-t(.25)*30))/sr)*np.exp(-t(.25)*18); pop=lambda:np.sin(2*np.pi*np.cumsum(420+500*t(.09)/.09)/sr)*np.exp(-t(.09)*38)
    for x in(9.1,12.7,15.7): add(land(),x,.55)
    for s in SAY: add(pop(),s[0]+.03,.30)
    for j in range(4): add(land(),9.9+.349*(j+.02),.22)
    add(land(),.48,.35); wavfile.write('m1.wav',sr,(np.tanh(a)*32000).astype(np.int16))
if __name__=='__main__':
    if len(sys.argv)>1: cv2.imwrite('sheet.jpg',np.hstack([cv2.resize(frame(float(x)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[1].split(',')])); sys.exit()
    sound(); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i m1.wav -af loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t {TOT} {OUT}'.split(),stdin=subprocess.PIPE)
    for i in range(round(TOT*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
