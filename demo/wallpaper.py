#!/usr/bin/env python3
"""Draw the Christmas desktop, reusing the shop from the graveyard page. wallpaper.py > wallpaper.html"""
import random,re,os
random.seed(24); here=os.path.dirname(os.path.abspath(__file__)); page=open(here+"/../graveyard/index.html").read()
shop=re.search(r'<svg id="shop".*?</svg>',page,re.S)[0]; inner=re.sub(r'^<svg[^>]*>|</svg>$','',shop); inner=re.sub(r'<g fill="#aebbc4">.*?</g>','',inner,flags=re.S)
R=random.uniform
def tree(x,y,h,lit=False):
    w=h*.52; s=f'<rect x="{x-h*.035}" y="{y-h*.08}" width="{h*.07}" height="{h*.1}" fill="#2a1d1a"/>'
    for i in range(4):
        t=y-h+i*h*.19; b=t+h*.36; q=w*(.36+.21*i)/2*1.25
        s+=f'<path d="M{x} {t}L{x+q} {b}Q{x} {b+h*.05} {x-q} {b}z" fill="{"#1f4a38" if lit else "#142c2c"}"/><path d="M{x} {t}L{x+q*.45} {t+h*.16}Q{x+q*.1} {t+h*.11} {x} {t+h*.17}Q{x-q*.15} {t+h*.1} {x-q*.45} {t+h*.16}z" fill="#dfe6ea" opacity="{.95 if lit else .5}"/>'
    if lit:
        for i in range(46):
            v=R(.2,.93); q=w*.42*v; s+=f'<circle cx="{x+R(-q,q)}" cy="{y-h+h*v}" r="{h*.012}" fill="{random.choice(["#f0b455","#e06a56","#9fd0e8","#f3ead2"])}"/>'
        s+=f'<circle cx="{x}" cy="{y-h}" r="{h*.14}" fill="url(#lamp)"/><path transform="translate({x} {y-h}) scale({h/420})" d="M0-26 7-8 26-7 11 5 16 24 0 13-16 24-11 5-26-7-7-8z" fill="#ffd98a"/>'
    return s
def house(x,y,k,name=None):
    g=inner.replace("Fezziwig Toys",name) if name else inner
    return f'<g transform="translate({x} {y}) scale({k})">{g}</g>'
o=['<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:FellSC;src:url(../graveyard/fonts/IMFellEnglishSC.woff2)}body{margin:0;background:#0a0f16}svg.w{display:block}.pane{fill:#f0b455}.glow{fill:url(#g)}</style><svg class="w" xmlns="http://www.w3.org/2000/svg" width="3840" height="2160" viewBox="0 0 3840 2160"><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0a0f16"/><stop offset=".55" stop-color="#16263a"/><stop offset="1" stop-color="#3a5064"/></linearGradient><linearGradient id="sn" x2="0" y2="1"><stop stop-color="#dfe6ea"/><stop offset="1" stop-color="#8ea2b0"/></linearGradient><radialGradient id="lamp"><stop stop-color="#f0b455" stop-opacity=".65"/><stop offset="1" stop-color="#f0b455" stop-opacity="0"/></radialGradient><radialGradient id="mo"><stop stop-color="#f3ead2" stop-opacity=".35"/><stop offset="1" stop-color="#f3ead2" stop-opacity="0"/></radialGradient></defs><rect width="3840" height="2160" fill="url(#sky)"/>']
for _ in range(260): o.append(f'<circle cx="{R(0,3840):.0f}" cy="{R(0,1200):.0f}" r="{R(.8,3):.1f}" fill="#f3ead2" opacity="{R(.2,.9):.2f}"/>')
o.append('<circle cx="2980" cy="430" r="520" fill="url(#mo)"/><circle cx="2980" cy="430" r="170" fill="#f3ead2"/><g fill="#d9cfb6" opacity=".6"><circle cx="2930" cy="390" r="34"/><circle cx="3040" cy="470" r="24"/><circle cx="2960" cy="510" r="16"/></g>')
# the sleigh crosses the moon
deer=lambda x,y:f'<g transform="translate({x} {y})"><path d="M0 0q16-9 34-2l10-15 9 1 3 6-9 5-5 16-3 20-4 0 0-17-18-1-9 17-4 0 5-19z"/><path d="M46-16l-4-14m2 7 7-7m0 14 5-12" fill="none" stroke="#0a0f16" stroke-width="2.500"/></g>'
o.append('<g fill="#0a0f16" transform="translate(2790 470) rotate(-13) scale(1.05)"><path d="M0 0q-6-30 10-32l8 14h38l6-12 8 2-6 34q-30 8-58 2zM-6 18h72q12-2 12-12" stroke="#0a0f16" stroke-width="4"/><circle cx="34" cy="-30" r="12"/><path d="M24-36q8-20 26-8l-6 8z"/><path d="M66-8 330-10" stroke="#0a0f16" stroke-width="2"/>'+deer(104,-2)+deer(184,-4)+deer(264,-6)+'</g>')
o.append('<path d="M0 1500Q500 1330 1050 1470T2150 1420 3050 1450 3840 1370V2160H0z" fill="#53697c"/>')
for _ in range(70):
    x=R(0,3840); o.append(tree(x,1500+R(-10,50),R(110,230)))
o.append('<path d="M0 1690Q600 1560 1300 1660T2600 1630 3840 1600V2160H0z" fill="#9fb0bb"/>')
o+= [house(1180,1395,.72,"Cratchit &amp; Co"),house(2180,1370,.74,"Marley’s Bank"),house(1700,1400,.66,"Humbug Inn")]
for x,h in((1090,270),(1520,230),(2090,260),(2560,300),(980,200)): o.append(tree(x,1700,h))
o.append('<path d="M0 1860Q700 1740 1500 1850T2900 1800 3840 1840V2160H0z" fill="url(#sn)"/>')
o.append(house(170,1250,1.6)); o.append(tree(3370,1960,900,True)); o.append(tree(960,1930,420)); o.append(tree(2900,1900,360))
for x,c,r in((3130,"#a33b32","#f3ead2"),(3240,"#1f4a38","#f0b455"),(3480,"#7a4a86","#f3ead2"),(3580,"#a33b32","#f0b455")):
    h=random.choice((80,105)); o.append(f'<g transform="translate({x} {1985-h})"><rect width="92" height="{h}" fill="{c}"/><path d="M46 0v{h}M0 {h/2}h92" stroke="{r}" stroke-width="10"/><path d="M46 0q-34-34-36-6 6 12 36 6 34-34 36-6-6 12-36 6z" fill="none" stroke="{r}" stroke-width="8"/></g>')
for _ in range(420): o.append(f'<circle cx="{R(0,3840):.0f}" cy="{R(0,2160):.0f}" r="{R(1.500,7):.1f}" fill="#fff" opacity="{R(.15,.75):.2f}"/>')
# fairy lights along the top, just under the menu bar
P=[(i*320,95) for i in range(13)]; o.append('<path fill="none" stroke="#1f3a30" stroke-width="7" d="M0 95'+''.join(f'Q{x-160} 215 {x} {y}' for x,y in P[1:])+'"/>')
for i in range(12):
    for j,t in enumerate((.14,.38,.62,.86)):
        x=i*320+320*t; y=95+240*t*(1-t); c=("#e06a56","#f0b455","#7fb893","#9fd0e8")[(i+j)%4]; o.append(f'<circle cx="{x}" cy="{y+24}" r="52" fill="{c}" opacity=".18"/><ellipse cx="{x}" cy="{y+24}" rx="13" ry="20" fill="{c}"/>')
print("".join(o)+"</svg>")
