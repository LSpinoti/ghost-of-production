#!/usr/bin/env python3
"""The post's lead picture. before-after.py DARK.png LIT.png > page.html   (frames of the graveyard page, both on 19 January 2038)"""
import sys,os,cast
H=os.path.dirname(os.path.abspath(__file__)); d,l=[os.path.abspath(x) for x in sys.argv[1:3]]
put=lambda s,x,y,k=1:f'<div style="position:absolute;left:{x}px;top:{y}px;transform:scale({k});transform-origin:0 0">{s}</div>'
side=lambda c,img,h,t,who:f'<section class={c} style="background:url(file://{img}) -20px -120px"><h2>{h}</h2><h1>19 January 2038</h1><p>{t}</p>{who}</section>'
print(f"""<!DOCTYPE html><meta charset=utf-8><style>@font-face{{font-family:Fell;src:url(file://{H}/../graveyard/fonts/IMFellEnglish.woff2)}}@font-face{{font-family:SC;src:url(file://{H}/../graveyard/fonts/IMFellEnglishSC.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1880px;height:940px;overflow:hidden;background:#0a0f16;display:flex;gap:8px}}section{{position:relative;width:936px;height:940px;text-align:center;overflow:hidden}}section:before{{content:"";position:absolute;inset:0 0 auto;height:350px;background:linear-gradient(#0a0f16 82%,#0a0f1600)}}section>h1,section>h2,section>p{{position:relative}}
h2{{font:400 46px/1 SC;color:#e7d9b0;padding-top:42px}}h1{{font:400 112px/1.15 Fell;margin-top:6px}}p{{font:52px/1.2 Fell;color:#fff8e6}}.a h1{{color:#e2604c}}.b h1{{color:#fff8e6}}</style>
{side("a",d,"Without the repair","Nobody can log in.",put(cast.fezziwig("shock"),590,540))}{side("b",l,"With the Ghost’s repair","Business as usual.",put(cast.ghost("happy"),610,330,.85)+put(cast.fezziwig("cheer"),590,540))}""")
