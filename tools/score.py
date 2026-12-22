#!/usr/bin/env python3
"""Score the film. score.py MARKS.json LENGTH OUT.wav   (needs numpy, scipy)
An original arrangement of "God Rest Ye Merry, Gentlemen", a traditional carol in the public domain. Everything is synthesised here; no samples."""
import json,sys
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
M={m["mark"]:m["at"] for m in json.load(open(sys.argv[1]))}; T=float(sys.argv[2]); R=48000; N=int((T+1)*R); rng=np.random.default_rng(1843)
hz=lambda n:440*2**((n-69)/12); dry=np.zeros((N,2)); wet=np.zeros((N,2))
def put(x,t,pan=0,g=1,w=.5):
    i=int(t*R); x=x[:max(0,N-i)]*g; st=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1); dry[i:i+len(x)]+=st*(1-w*.5); wet[i:i+len(x)]+=st*w
def box(n,l=2.6):
    t=np.arange(int(l*R))/R; f=hz(n); return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*d) for k,a,d in((1,1,2.2),(2,.18,3.6),(3.01,.22,6),(5.43,.13,11),(8.9,.05,18)))*np.minimum(1,t/.002)
def bell(n,l=9):
    t=np.arange(int(l*R))/R; f=hz(n); return sum(a*np.sin(2*np.pi*f*k*t+k)*np.exp(-t*d) for k,a,d in((.5,.6,.35),(1,1,.5),(1.19,.7,.7),(1.5,.35,.9),(2,.55,1.1),(2.74,.25,1.8),(3.0,.2,2.2),(4.1,.12,3.5)))*np.minimum(1,t/.004)
def strings(n,l,att=.5,rel=.9,cut=1500):
    t=np.arange(int((l+rel)*R))/R; x=np.zeros(len(t))
    for d in(-.07,-.03,.02,.06): x+=2*((hz(n+d)*t+rng.random())%1)-1
    x*=1+.012*np.sin(2*np.pi*5.1*t+n); x=sosfilt(butter(3,cut,fs=R,output="sos"),x); return x*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(l+rel-t)/rel))/4
A=[(64,1),(64,1),(71,1),(71,1),(69,1),(67,1),(66,1),(64,1),(62,1),(64,1),(66,1),(67,1),(69,1),(71,3)]
B=[(71,1),(72,1),(69,1),(71,1),(72,1),(74,1),(76,1),(71,1),(69,1),(67,1),(64,1),(66,1),(67,1),(69,2)]
C=[(67,1),(69,1),(71,2),(72,1),(71,1),(71,1),(69,1),(67,1),(66,1),(64,2),(67,.5),(66,.5),(64,1),(69,2),(67,1),(69,1),(71,1),(72,1),(74,1),(76,1),(71,1),(69,1),(67,1),(66,1)]
def tune(notes,t,b,stop=1e9,up=12,g=.3,play=box):
    for n,d in notes:
        if t<stop: put(play(n+up),t+rng.normal(0,.006),rng.uniform(-.35,.35),g*rng.uniform(.85,1.05),.8)
        t+=d*b
    return t
# 1. A lonely music box, cut off mid-phrase when the lights go out
die=M["death"]; b=(die-.7)/23; tune(A+A[:8],.6,b,die-.15,g=.26)
put(strings(40,die-4,3,.3,500),4,0,.10,.6)
# 2. The dead shop: a bell, a drone, wind
put(bell(40),die,0,.34,.9); put(bell(40),die+4.2,.1,.22,.9)
L=M["repair"]-die; put(strings(28,L,2.5,3,320),die+.4,0,.13,.5); put(strings(35,L-2,5,3,380),die+1.5,0,.05,.6)
t=np.arange(int(L*R))/R; wind=sosfilt(butter(2,[260,900],"band",fs=R,output="sos"),rng.normal(0,1,len(t)))*(.55+.45*np.sin(2*np.pi*t/7.3))*np.minimum(1,t/3)*np.minimum(1,(L-t)/3); put(wind,die,.2,.016,.7)
i=0; t0=M["wall"]+.2
while t0<M["log"]-1.2: put(box(83-(i*5)%12,1.2),t0,rng.uniform(-.7,.7),.05,.9); t0+=.27; i+=1   # letters
put(bell(40),M["raise"]+3.2,0,.36,.9); put(bell(47),M["words"]+.1,.2,.16,.9)
tune(B,M["words"]+.6,(M["repair"]-M["words"]-.8)/15,g=.17,up=0)
# 3. The carol comes back, warm, and ends when the film does
s0=M["repair"]; e=M["end"]; b=(e-s0)/73; tune(A+A+B+C,s0,b,g=.42); 
tune(A+B+C,s0+16*b,b,g=.15,up=0,play=lambda n:strings(n,b*1.05,.12,.35,2300))
Em,D,G,Am,Bm,Cc,BB=(40,52,55,59),(38,50,57,62),(43,50,55,59),(45,52,57,60),(47,54,59,62),(36,52,55,60),(35,51,54,59)
bars=[Em,G,Cc,BB,Em,G,Cc,BB,Am,G,Cc,D,G,Bm,Em,D,G,BB]; w=s0+b
for k,c in enumerate(bars):
    for j,n in enumerate(c): put(strings(n,4*b,.35,.7,700 if k<4 else 1250),w,(-.4,.3,-.15,.4)[j],(.24,.09,.09,.08)[j]*(.75 if k<4 else 1.1),.6)
    if k>=4: put(box(c[0]+24,1.8),w,-.3,.05,.8); put(box(c[2]+12,1.6),w+2*b,.3,.045,.8)
    w+=4*b
for j,n in enumerate((28,40,52,56,59,64,68)): put(strings(n,T-e-3.2,.25,3,1500),e,(-.4,.4,-.2,.2,0,.3,-.3)[j],.09,.7)  # E major at last
for j,n in enumerate((64,68,71,76,80,83,88)): put(box(n,5),e+.05+j*.17,-.5+j*.16,.16,.9)
put(bell(52),e,0,.22,.9)
h=np.arange(int(3.4*R))/R; ir=np.stack([sosfilt(butter(1,5200,fs=R,output="sos"),rng.normal(0,1,len(h)))*np.exp(-h*2.1) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
x=dry+.55*np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1); x=x[:int(T*R)]
x=sosfilt(butter(2,30,"high",fs=R,output="sos"),x,axis=0); f=int(1.4*R); x[-f:]*=np.linspace(1,0,f)[:,None]**1.5; x=np.tanh(x/np.abs(x).max()*1.3)*.8; wavfile.write(sys.argv[3],R,(x*32767).astype(np.int16))
