#!/usr/bin/env python3
"""Draw the pictures in the README and the post. pictures.py TAKE.mp4 COVER.png   (needs ffmpeg, chromium)
The shop pictures use frames of the filmed run. The one about requests is an illustration of runs/02-requests."""
import sys,os,subprocess as sp,tempfile,cast
from concurrent.futures import ThreadPoolExecutor as P
TAKE,COVER=[os.path.abspath(x) for x in sys.argv[1:3]]; H=os.path.dirname(os.path.abspath(__file__)); D=H+"/../docs"; T=tempfile.mkdtemp()
def shoot(src,out,w,h): sp.run(["chromium","--headless=new",f"--user-data-dir={T}/{os.path.basename(out)}.p","--hide-scrollbars","--allow-file-access-from-files",f"--window-size={w},{h}","--virtual-time-budget=2500",f"--screenshot={out}","file://"+src],check=True,capture_output=True)
def draw(name,w,h,body):
    f=f"{T}/{name}.html"; open(f,"w").write(CSS+f'<body style="width:{w}px;height:{h}px">{body}</body>'); shoot(f,f"{D}/{name}.png",w,h)
def frame(name,t): sp.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",TAKE,"-frames:v","1","-vf","crop=1920:1080:1920:0",f"{T}/{name}.png"],check=True)
def tests(name,alive): # the graveyard page with another name over the door
    p=open(H+"/../graveyard/index.html").read().replace("url(fonts/",f"url(file://{H}/../graveyard/fonts/").replace("</body>",f'<style>#date{{display:none}}#shop *{{transition:none!important}}</style><script>$("#sign").textContent="Requests’ tests";life({str(alive).lower()});life=()=>{{}}</script></body>').replace('Q.has("clean")',"true")
    f=f"{T}/{name}.html"; open(f,"w").write(p); shoot(f,f"{T}/{name}.png",1920,1080)
CSS=f"""<!DOCTYPE html><meta charset=utf-8><style>@font-face{{font-family:Fell;src:url(file://{H}/../graveyard/fonts/IMFellEnglish.woff2)}}@font-face{{font-family:SC;src:url(file://{H}/../graveyard/fonts/IMFellEnglishSC.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{overflow:hidden;background:#0a0f16;display:flex;gap:8px;color:#fff8e6}}section{{position:relative;flex:1;text-align:center;overflow:hidden}}section:before{{content:"";position:absolute;inset:0 0 auto;height:350px;background:linear-gradient(#0a0f16 82%,#0a0f1600)}}section>h1,section>h2,section>p{{position:relative}}
h2{{font:400 46px/1 SC;color:#e7d9b0;padding-top:42px}}h1{{font:400 108px/1.2 Fell;margin-top:6px;white-space:nowrap}}p{{font:52px/1.2 Fell}}.a h1{{color:#e2604c}}
.s h2{{font-size:62px;color:#f0b455;padding-top:38px}}.s p{{font-size:41px;line-height:1.22;margin-top:16px;padding:0 34px;text-wrap:balance}}</style>"""
put=lambda s,x,y,k=1:f'<div style="position:absolute;left:{x}px;top:{y}px;transform:scale({k});transform-origin:0 0">{s}</div>'
side=lambda c,img,h,d,t,who,at="-20px -120px":f'<section class={c} style="background:url(file://{T}/{img}.png) {at}"><h2>{h}</h2>{f"<h1>{d}</h1>" if d else ""}<p>{t}</p>{who}</section>'
with P(6) as p: [f.result() for f in [p.submit(frame,"dark",159),p.submit(frame,"lit",1350),p.submit(frame,"pile",177.5),p.submit(frame,"stone",225),p.submit(tests,"tdark",False),p.submit(tests,"tlit",True)]]
F,G=cast.fezziwig,cast.ghost; wall=f'<div style="position:absolute;inset:0;background:url({H}/wallpaper.png) -1750px -480px/3000px auto"></div>'
play='<svg style="position:absolute;left:1108px;top:300px;filter:drop-shadow(0 8px 24px #000a)" width="220" height="155" viewBox="0 0 300 212"><rect width="300" height="212" rx="54" fill="#e2341d"/><path d="M118 58l84 48-84 48z" fill="#fff"/></svg>'
J=[("before-after",1880,940,side("a","dark","Without the repair","19 January 2038","Nobody can log in.",put(F("shock"),590,540))+side("b","lit","With the Ghost’s repair","19 January 2038","Business as usual.",put(G("happy"),610,330,.85)+put(F("cheer"),590,540))),
("requests",1880,940,side("a","tdark","Without the repair","17 February 2027","A certificate expires, and a test fails.",put(G("calm"),590,480,1.1))+side("b","tlit","With the Ghost’s repair","17 February 2027","The tests still pass.",put(G("happy"),590,480,1.1))),
("how-it-works",1890,860,side("s","stone","1. The workshop","","OpenClaw reads the software and builds a repair.",put(G("happy"),165,350,1.1),"-1000px 900px").replace("<h2>",wall+'<div style="position:absolute;inset:0 0 auto;height:350px;background:linear-gradient(#0a0f16 82%,#0a0f1600)"></div><h2>',1)+side("s","pile","2. The future","","A sealed copy, with its clock wound forward. OpenShell lets nothing out.","","-545px -200px")+side("s","stone","3. The check","","The date is tested again from scratch. Only then is it carved in stone.",put(F("sad"),20,425),"-1270px -200px")),
("video",2000,840,f'<div style="position:relative;width:2000px;height:840px;background:url(file://{COVER}) 0 0/2000px 840px">{play}</div>')]
with P(4) as p: list(p.map(lambda j:draw(*j),J))
