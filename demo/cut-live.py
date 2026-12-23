#!/usr/bin/env python3
"""Cut the filmed run into a short, captioned demo. cut-live.py LIVE_DIR MUSIC OUT.mp4   (needs ffmpeg, chromium)
Every shot is from the recording. Long waits are sped up. OpenClaw's words come from the same session, reopened in a taller window."""
import subprocess as sp,sys,os,html,json,re,glob
import cast
from concurrent.futures import ThreadPoolExecutor as P
L,MUSIC,OUT=[os.path.abspath(x) for x in sys.argv[1:4]]; H=os.path.dirname(os.path.abspath(__file__)); T=L+"/parts"; os.makedirs(T,exist_ok=True)
t0=float(open(L+"/take1.start").read()); E=[{**json.loads(l)} for l in open(L+"/events.jsonl")]
for e in E: e["t"]-=t0
trips=[e for e in E if e["kind"]=="depart"]
at=lambda k,i=None,d=None:next(e["t"] for e in E if e["kind"]==k and (i is None or e.get("id")==i) and (d is None or e.get("date")==d))
hunt=trips[1]["id"]; fix=next(e["id"] for e in trips if e["why"]=="rescue"); wall=next(e for e in E if e["kind"]=="return" and e["id"]==hunt)["wall"]
line=next(l for l in open(f"{L}/wall/{hunt}.log") if ":587" in l); m=re.search(r"DENIED (\S+) -> (\S+)",line)
log=f'<p class=log><b>DENIED</b> {html.escape(m[1])} → {html.escape(m[2])}</p>'
CSS=f"""<!DOCTYPE html><meta charset=utf-8><style>@font-face{{font-family:Fell;src:url(file://{H}/../graveyard/fonts/IMFellEnglish.woff2)}}@font-face{{font-family:SC;src:url(file://{H}/../graveyard/fonts/IMFellEnglishSC.woff2)}}@font-face{{font-family:Plex;src:url(file://{H}/../graveyard/fonts/IBMPlexMono.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;position:relative}}.c{{position:absolute;left:110px;right:110px;text-align:center;font:68px/1.2 Fell;color:#fff8e6;text-shadow:0 0 14px #0a0f16,0 0 14px #0a0f16,0 2px 5px #0a0f16;text-wrap:balance}}
.pill{{background:#0a0f16e8;padding:12px 44px 18px;border-radius:18px;text-shadow:none}}.log{{font:34px/1.3 Plex;margin-top:22px;color:#fff8e6}}.log b{{color:#ff7d68}}.end{{font:44px/1.3 SC;color:#f0b455;margin-top:16px}}.full{{background:#0a0f16;display:grid;place-content:center;gap:34px}}.full .c{{position:static;font-size:92px;padding:0 160px}}
.w{{position:absolute;left:80px;width:1760px;border-radius:14px;overflow:hidden;box-shadow:0 18px 60px #000b;border:6px solid #1b2836;border-top:0}}.w h1{{background:#1b2836;color:#e7d9b0;font:400 36px/60px SC;padding:0 22px}}.w div{{background-image:url(file://{L}/answer.png);background-color:#0c121a;background-repeat:no-repeat;margin-left:0}}
.v{{background:url(file://{H}/wallpaper.png) 0 0/1920px 1080px}}</style>"""
cap=lambda t,y=300,x="":f'<body><div class=c style="top:{y}px">{t}{x}</div>'
def term(blocks,t,top): # blocks are (first,last) pixel rows of answer.png
    b='<div style="height:30px;background:#0c121a"></div>'.join(f'<div style="height:{b-a}px;background-position:14px -{a}px"></div>' for a,b in blocks)
    return f'<body class=v><div class=w style="top:{top}px"><h1>OpenClaw</h1><div style="height:26px;background:#0c121a"></div>{b}<div style="height:22px;background:#0c121a"></div></div><div class=c style="bottom:52px"><span class=pill>{t}</span></div>'
page="crop=1920:1080:1920:0"; ask="crop=1720:968:100:84,scale=1920:1080:flags=lanczos"
j18,j19=at("day",hunt,"2038-01-18"),at("day",hunt,"2038-01-19"); ret=at("return",hunt); bur=at("buried"); f38=at("day",fix,"2038-01-19"); fend=at("return",fix); spa=at("spared")
F=lambda mood,x=1225,y=650,hop=0:("fz-"+mood,x,y,hop)
G=lambda mood,x=965,y=462:("gh-"+mood,x,y,0)
# (name, source start, source end, seconds on screen, crop, overlay, cast). No source means a still.
SH=[("intro",2.0,5.3,3.3,page,cap("This is Mr. Fezziwig. His toy shop is doing fine."),[F("wave")]),
("ghost",5.3,9.0,3.7,page,cap("But the software it runs on has a day it will break."),[F("worry"),G("calm")]),
("ask",3.4,6.5,3.1,ask,cap("So he asks the Ghost, which is OpenClaw.",770),[F("worry",60,725),G("calm",1610,750)]),
("hunt",at("depart",hunt)+.3,j19-.5,5.6,page,cap("The Ghost copies his software, and winds the copy’s clock forward."),[F("smile"),G("calm")]),
("dead",j19-.5,j19+4.3,4.6,page,cap("When the clock reaches this day, it breaks. Nobody can log in."),[F("shock"),G("calm")]),
("mail",ret-1.1,ret+3.4,4.5,page,cap("It’s only a test, but the copy doesn’t know that. It tries to send real emails."),[F("shock"),G("calm")]),
("deny",ret+3.4,ret+7.6,4.2,page,cap("OpenShell blocks every one.",300,log),[F("smile"),G("happy")]),
("stone",bur+.7,bur+4.7,4.0,page,cap("The date is checked, then carved in stone."),[F("sad"),G("calm")]),
("build",None,None,5.0,None,term([(566,658),(706,850)],"The Ghost builds a repair.",150),[F("smile",985,585),G("happy",1330,660)]),
("works",f38+1.7,f38+5.7,4.0,page,cap("Same test, same day, with the repair. It works!"),[F("cheer",hop=5),G("happy")]),
("on",f38+5.7,fend-.2,3.6,page,cap("It keeps on working…"),[F("smile"),G("happy")]),
("spared",spa-.1,spa+4.4,4.3,page,cap("…until 2106."),[F("cheer",hop=4),G("happy")]),
("answer",None,None,7.5,None,term([(1692,1844),(1882,2124)],"He has 11 years to fix the real one.",130),[]),
("end",spa+12,spa+17,5.0,page,cap("Merry Christmas, Mr. Fezziwig.",300,'<p class=end>The Ghost of Production Yet to Come</p>'),[F("wave"),G("happy")])]
def render(h,png,i,size="1920,1080"):
    sp.run(["chromium","--headless=new",f"--user-data-dir={T}/p{i}","--hide-scrollbars","--allow-file-access-from-files","--default-background-color=00000000",f"--window-size={size}","--virtual-time-budget=2500",f"--screenshot={png}","file://"+h],check=True,capture_output=True)
def actor(n):
    k,m=n.split("-"); h=f"{T}/{n}.html"; open(h,"w").write("<style>body{margin:0}svg{display:block}</style>"+(cast.fezziwig(m) if k=="fz" else cast.ghost(m))); render(h,f"{T}/{n}.png",n,"500,400")
FADE=[0]+[1/30 if a[2] is not None and a[2]==b[1] else .55 for a,b in zip(SH,SH[1:])] # shots that follow on in the recording join without a dissolve
def shot(i,s): # the background only; it runs on past its end so the next shot can dissolve over it
    n,a,b,d,crop,ov,who=s; h=f"{T}/{n}.html"; png=f"{T}/{n}.png"; open(h,"w").write(CSS+ov); render(h,png,i); x=.6
    enc=["-r","30","-t",f"{d+x:.4f}","-an","-c:v","libx264","-preset","fast","-crf","14","-pix_fmt","yuv420p",f"{T}/{n}.mp4"]
    if a is None: sp.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",png,*enc],check=True); return
    real=abs(d/(b-a)-1)<.15; tail=(x if real else 0)
    sp.run(["ffmpeg","-v","error","-y","-ss",f"{a:.3f}","-t",f"{b-a+tail:.3f}","-i",L+"/take1.mp4","-vf",f"setpts=(PTS-STARTPTS)*{d/(b-a):.5f},fps=30,{crop},tpad=stop_mode=clone:stop_duration=2",*enc],check=True)
with P(4) as p: list(p.map(actor,sorted({w[0] for s in SH for w in s[6]})))
with P(4) as p: list(p.map(lambda x:shot(*x),enumerate(SH)))
starts=[sum(x[3] for x in SH[:i]) for i in range(len(SH))]; tot=sum(x[3] for x in SH); dead=starts[4]+.5
g="";v="0:v"
for i in range(1,len(SH)): g+=f"[{v}][{i}:v]xfade=transition=fade:duration={FADE[i]:.4f}:offset={starts[i]:.4f}[x{i}];"; v=f"x{i}"
src=sp.Popen(["ffmpeg","-v","error",*[y for x in SH for y in("-i",f"{T}/{x[0]}.mp4")],"-filter_complex",g+f"[{v}]format=rgb24[z]","-map","[z]","-t",str(tot),"-r","30","-f","rawvideo","-"],stdout=sp.PIPE)
BELL=float(os.environ.get("BELL","16.043"))
out=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-ss",str(max(0,BELL-dead)),"-i",MUSIC,"-filter_complex",f"[1]afade=t=in:d=0.6,afade=t=out:st={tot-3}:d=3[a]","-map","0:v","-map","[a]","-t",str(tot),"-c:v","libx264","-preset","fast","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT],stdin=sp.PIPE)
import numpy as np; from PIL import Image; from math import sin
def load(f):
    im=np.asarray(Image.open(f).convert("RGBA")).astype(np.float32); ys,xs=np.where(im[...,3]>0); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); return im[box[1]:box[3],box[0]:box[2]],box
A={n:load(f"{T}/{n}.png") for n in {w[0] for s in SH for w in s[6]}}; C={i:load(f"{T}/{s[0]}.png") for i,s in enumerate(SH) if s[1] is not None}
def paste(fr,im,x,y,al=1):
    x,y=round(x),round(y); h,w=im.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(1920,x+w),min(1080,y+h)
    if x0>=x1 or y0>=y1 or al<=0: return
    c=im[y0-y:y1-y,x0-x:x1-x]; a=c[...,3:]/255*al; d=fr[y0:y1,x0:x1]; d[:]=(d*(1-a)+c[...,:3]*a+.5).astype(np.uint8)
ease=lambda k:(lambda k:k*k*(3-2*k))(min(1,max(0,k)))
def who(i,kind): # where a character is in a shot; off to the right when not in it
    w=next((w for w in SH[i][6] if w[0].startswith(kind)),None); return w or (None,2000,650 if kind=="fz" else 462,0)
for f in range(round(tot*30)):
    b=src.stdout.read(1920*1080*3)
    if len(b)<1920*1080*3: break
    fr=np.frombuffer(b,np.uint8).reshape(1080,1920,3).copy(); t=f/30; i=max(k for k in range(len(SH)) if starts[k]<=t+1e-6); u=t-starts[i]
    for kind in("gh","fz"):
        now=who(i,kind); was=who(i-1,kind) if i else now; far=abs(now[1]-was[1])>400; k=ease(u/(1.1 if far else .8)); m=ease(u/.25)
        x=was[1]+(now[1]-was[1])*k; y=was[2]+(now[2]-was[2])*k
        if kind=="gh": x+=12*sin(t*1.1); y+=13*sin(t*2)
        else: y-=abs(sin(t*4.5))*26*(ease(u/.4) if now[3] and not was[3] else 1-ease(u/.4) if was[3] and not now[3] else 1 if now[3] else 0)+(abs(sin(k*12))*14 if was[1]!=now[1] else 0)
        a,c=was[0] or now[0],now[0] or was[0]
        if not c: continue
        # keep the body solid while the face changes
        if m<1 and a!=c: paste(fr,A[a][0],x+A[a][1][0],y+A[a][1][1])
        paste(fr,A[c][0],x+A[c][1][0],y+A[c][1][1],1 if a==c else m)
    if i in C: d=SH[i][3]; late=.7 if i and any(abs(who(i,q)[1]-who(i-1,q)[1])>400 for q in('fz','gh')) else .1; # let the characters pass first
    if i in C: paste(fr,C[i][0],C[i][1][0],C[i][1][1],min(ease((u-late)/.35),ease((d-u)/.25)))
    out.stdin.write(fr.tobytes())
out.stdin.close(); src.stdout.close(); out.wait(); print(f"{OUT}: {tot:.1f}s, {f+1} frames, breaks at {dead:.1f}s")
