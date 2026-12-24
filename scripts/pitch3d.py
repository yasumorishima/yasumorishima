"""Rotating 3D view of real pitch paths (assets/cards/pitch3d.gif).

Run by hand: python scripts/pitch3d.py statcast_search.csv out.gif
Needs numpy, pandas, pillow. The CSV is a Baseball Savant search export.
"""
import sys, math, numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
csv,out=sys.argv[1:3]
W,H,SS,N=720,400,2,100
BG=(13,17,23)
P=[('4-Seam Fastball','#338ced'),('Split-Finger','#e76624'),('Curveball','#00a888')]
PLATE=17/12
d=pd.read_csv(csv).dropna(subset=['vx0','vy0','vz0','ax','ay','az','release_pos_x','release_pos_z','release_extension'])
def params(r): return [r[k] for k in('vx0','vy0','vz0','ax','ay','az')]
def path(r,n=40):
    vx,vy,vz,ax,ay,az=params(r)
    yr=60.5-r.release_extension
    def t_at(y): return (-vy-math.sqrt(vy*vy-2*ay*(50-y)))/ay
    t0,t1=t_at(yr),t_at(PLATE)
    # position at y=50 recovered from the measured plate crossing
    x50=r.plate_x-vx*t1-.5*ax*t1*t1; z50=r.plate_z-vz*t1-.5*az*t1*t1
    t=np.linspace(t0,t1,n)
    return np.stack([x50+vx*t+.5*ax*t*t,50+vy*t+.5*ay*t*t,z50+vz*t+.5*az*t*t],1),t1-t0
rng=np.random.RandomState(7); sets=[]
for name,col in P:
    g=d[(d.pitch_name==name)&d.plate_x.notna()]
    s=[path(r) for _,r in g.iterrows()]
    paths=np.array([a for a,_ in s]); dur=np.mean([b for _,b in s])
    pick=rng.choice(len(paths),35,replace=False)
    sets.append((name,tuple(int(col[i:i+2],16) for i in(1,3,5)),paths.mean(0),paths[pick],dur,g.release_speed.mean(),len(g)))
    print(name,len(g),round(dur,3),paths.mean(0)[-1])
TARGET=np.array([0,24,3.1])
def cam(f):
    a=2*math.pi*f/N
    az=math.radians(-34+30*math.cos(a)); el=math.radians(13+5*math.sin(a)); R=44
    pos=TARGET+R*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])
    fw=(TARGET-pos)/R; rt=np.cross(fw,[0,0,1]); rt/=np.linalg.norm(rt); up=np.cross(rt,fw)
    def raw(p):
        q=np.atleast_2d(p)-pos; z=q@fw
        return np.stack([q@rt/z,-q@up/z],1),1/z
    # keep mound, paths and strike zone inside the frame from every angle
    key=np.concatenate([[[-1,60.5,0],[1,60.5,0],[-1.6,0,0],[1.6,0,0],[-1.2,PLATE,4],[1.2,PLATE,4]]]+[q.reshape(-1,3) for *_,q in [(0,s[3]) for s in sets]])
    b,_=raw(key); lo,hi=b.min(0),b.max(0)
    box=np.array([[60,92],[W-50,H-34]])*SS
    g=((box[1]-box[0])/(hi-lo)).min(); mid=(lo+hi)/2; c=box.mean(0)
    def pr(p):
        q,k=raw(p); return (q-mid)*g+c,k*g
    return pr
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f1=ImageFont.truetype(F.replace('.ttf','-Bold.ttf'),18*SS);f2=ImageFont.truetype(F,12*SS);f3=ImageFont.truetype(F.replace('.ttf','-Bold.ttf'),13*SS)
def mix(c,a): return tuple(int(b+(x-b)*a) for x,b in zip(c,BG))
def line(dr,pts,c,w): dr.line([tuple(p) for p in pts],fill=c,width=w,joint='curve')
sz=[d.sz_bot.mean(),d.sz_top.mean()]; hw=17/24
frames=[]
for f in range(N):
    im=Image.new('RGB',(W*SS,H*SS),BG);dr=ImageDraw.Draw(im);pr=cam(f)
    for y in range(0,61,10): line(dr,pr([[-7,y,0],[7,y,0]])[0],(33,40,50),SS)
    for x in(-7,-3.5,0,3.5,7): line(dr,pr([[x,0,0],[x,60,0]])[0],(33,40,50),SS)
    # rubber and home plate
    dr.polygon([tuple(p) for p in pr([[-1,60.3,0],[1,60.3,0],[1,60.8,0],[-1,60.8,0]])[0]],fill=(150,158,168))
    dr.polygon([tuple(p) for p in pr([[-hw,PLATE,0],[hw,PLATE,0],[hw,.7,0],[0,0,0],[-hw,.7,0]])[0]],fill=(200,206,214))
    for _,c,_,many,*_ in sets:
        for q in many: line(dr,pr(q)[0],mix(c,.22),SS)
    for _,c,mean,*_ in sets: line(dr,pr(mean)[0],mix(c,.85),3*SS)
    z=[[-hw,PLATE,sz[0]],[hw,PLATE,sz[0]],[hw,PLATE,sz[1]],[-hw,PLATE,sz[1]],[-hw,PLATE,sz[0]]]
    line(dr,pr(z)[0],(230,237,243),2*SS)
    # balls: two throws per loop, real relative speed, about 1/4 speed
    T=(f%(N//2))/(N//2)*2.0   # seconds of display
    for _,c,mean,_,dur,*_ in sets:
        u=min(1,T/(dur*3.6)); i=u*(len(mean)-1); j=int(i)
        p=mean[j]+(mean[min(j+1,len(mean)-1)]-mean[j])*(i-j)
        s,k=pr(p); r=max(5*SS,.2*k[0]); x,y=s[0]
        dr.ellipse([x-r,y-r,x+r,y+r],fill=(245,247,250),outline=c,width=int(max(2*SS,r*.28)))
    dr.text((18*SS,14*SS),'Same release, three pitches',font=f1,fill=(230,237,243))
    dr.text((18*SS,39*SS),'Yoshinobu Yamamoto, 2026 regular season · Statcast',font=f2,fill=(139,148,158))
    for i,(n,c,_,_,_,v,m) in enumerate(sets):
        y=(H-70+i*20)*SS; dr.ellipse([18*SS,y+3*SS,28*SS,y+13*SS],fill=c)
        dr.text((36*SS,y),n.replace('Split-Finger','Splitter'),font=f3,fill=(230,237,243))
        dr.text((172*SS,y+SS),f'{v:.1f} mph',font=f2,fill=(139,148,158))
    t='thick line: season average · thin: 35 real pitches each'
    dr.text((18*SS,56*SS),t,font=f2,fill=(139,148,158))
    frames.append(im.resize((W,H),Image.LANCZOS))
strip=Image.new('RGB',(W,H*4));[strip.paste(frames[i*13],(0,H*i)) for i in range(4)]
q=strip.quantize(80,dither=0)
fr=[x.quantize(palette=q,dither=0) for x in frames]
fr[0].save(out,save_all=True,append_images=fr[1:],duration=50,loop=0,optimize=True,disposal=1)
sh=Image.new('RGB',(W*2,H*2));[sh.paste(frames[k],((i%2)*W,(i//2)*H)) for i,k in enumerate((0,17,36,62))];sh.save(out+'.png')
