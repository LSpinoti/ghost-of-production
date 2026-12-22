#!/usr/bin/env python3
"""Choose the real events for the demo video. cut.py SHOP_RUN REQUESTS_RUN > script.json"""
import json,sys,html,re
R=lambda d:[json.loads(l) for l in open(d+"/events.jsonl")]
def trips(L):
    T={}
    for e in L:
        if e["kind"] in("depart","day","return"): T.setdefault(e["id"],[]).append(e)
    return [t for t in T.values() if t[-1]["kind"]=="return"]
A,B=R(sys.argv[1]),R(sys.argv[2]); s=[]; add=s.append
q=[e for e in B if e["kind"] in("buried","spared")]
bury=next(e for e in A if e["kind"]=="buried"); save=next(e for e in A if e["kind"]=="spared")
def thin(t,must,n):
    d=t[1:-1]; k=max(1,len(d)//n); return [e for i,e in enumerate(d) if i%k==0 or e["date"] in must]
# the unrepaired trip that saw the death and sent the most
first=max((t for t in trips(A) if not t[0]["repair"] and any(d["date"]==bury["died"] and not d["alive"] for d in t[1:-1])),key=lambda t:sum(w["attempts"] for w in t[-1]["wall"]))
fixed=max((t for t in trips(A) if t[0]["repair"] and t[0]["why"]=="visit"),key=len)
end=next((i for i,e in enumerate(first) if e["kind"]=="day" and e["date"]==bury["died"]),len(first)-2); first=first[:end+1]+[first[-1]]
# The film is a poem. v() starts a couplet: it marks the time, shows the verse, and end() waits until the reader has had room to say it.
near=lambda on:add({"eval":f"document.body.classList.{'add' if on else 'remove'}('near')"})
def v(n,a,b,show=True): add({"mark":n,"vo":a+"\n"+b}); show and add({"say":a+"\n"+b})
end=lambda t=6.9:add({"hold":t})
W=open(f"{sys.argv[1]}/wall/{first[0]['id']}.log").read().splitlines(); pick=[l for l in W if ":587" in l][:7]+[l for l in W if ":443" in l][:2]
f=lambda l:re.sub(r"^\[[\d.]+\] \[sandbox\] \[OCSF \] \[ocsf\] ","",html.escape(l)).replace("DENIED","<b>DENIED</b>")
assert sum(w["attempts"] for w in first[-1]["wall"])==164 # the poem says so
add({"eval":"document.querySelector('#yard').replaceChildren()"})
a,b="’Twas the night before Christmas, and all through the stack,","Not a service was failing, no errors came back."
v("open",a,b,False); add({"card":a+"\n"+b}); end(7.2); add({"card":""})
v("ghost","Then up rose a Ghost, and it said, “Come and see","The last day on Earth that your software will be.”"); end()
add({"event":first[0]}); v("travel","OpenClaw sealed up a shop and its stock,","Then wound the years on with a turn of the clock.")
for e in thin(first,{bury["died"]},6)[:-1]: add({"event":e})
end(7.4); add({"event":next(e for e in first if e["kind"]=="day" and e["date"]==bury["died"])})
v("death","In twenty thirty-eight, with no warning, no shout,","On January nineteenth, the lights all went out."); end(7.4)
v("letters","The billing app, certain the future was now,","Sent email on email (or tried to, and how!)"); end(6.6)
v("wall","But OpenShell stood there, as firm as a wall,","And let through no letters. No, nothing at all."); add({"event":first[-1]}); end(7.2)
a,b="A hundred and sixty-four tries did it make,","And each was DENIED, for your customers’ sake."
v("log",a,b,False); add({"say":"","log":f"<h2>{a}<br>{b}</h2>"+"\n".join(re.sub(r"-&gt; (\S+)",r"-&gt; <i>\1</i>",f(l)) for l in pick)}); end(7.4); add({"log":""})
v("stone","Now, OpenClaw can’t mark its own work, you see:","A sexton must check it, as strict as can be."); end()
v("raise","It built it all fresh, and it tested the claim,","Then raised up a stone, and it chiselled the name."); add({"hold":3.2}); add({"event":bury}); end(7.6); near(1)
v("words","And there, for an epitaph, carved at its head,","Are the very last words that the database said."); end(8.6); near(0)
v("scrooge","“Oh, Spirit!” I cried. “Must it end in this way?","Or can it be changed, this unfortunate day?”"); end()
v("repair","The Ghost spoke no word, but it built a repair,","And went to that morning, to test it out there."); add({"event":fixed[0]}); add({"hold":4.6})
fx=thin(fixed,{bury["died"],save["until"]},7); k=next(i for i,e in enumerate(fx) if e["date"]==bury["died"])
for e in fx[:k+1]: add({"event":e})
end(7); v("alive","And what to my wondering eyes should appear,","But a shop full of light, in that terrible year!"); end()
v("onward","On, forties! On, fifties! On, sixties and more!","To twenty-one-oh-six, with lights at the door!")
for e in fx[k+1:]: add({"event":e})
end(7.2)
no=[e for e in A if e["kind"]=="refused" and "isn't a death" in e["why"]]
v("refused","“The next day, it dies!” was the Ghost’s next report.","The sexton said, “No,” like a judge in a court."); add({"hold":3.2}); add({"event":no[-1]}); end(7.4)
v("spared","So the stone says no more than was proven as true:","“Not before,” it now reads, with a date that is new."); add({"event":save}); near(1); end(8.2); near(0)
v("doubt","“But who,” you may ask, “will still run it by then?”","So the Ghost lit its lantern, and went out again."); end()
add({"eval":"document.querySelector('#sign').textContent='Requests’ tests';document.querySelector('#pile').replaceChildren();document.querySelector('#tally').replaceChildren();document.querySelector('#state').textContent=''"})
v("requests","The tests for requests, which are passing today,","Will start to go wrong in eight weeks, sad to say,"); end(6.7)
v("certificate","For one small certificate, two years of age,","Runs out, and a red mark appears on the page."); add({"event":q[0]}); end(7.2)
v("fixed","The Ghost made a new one, and left all the rest:","It changed not a line of the code, or a test."); add({"event":q[1]}); end(7.2)
a,b="And I heard it exclaim, as it faded from sight,","“Happy Christmas to all, and to all a green light!”"
v("end",a,b,False); add({"say":"","card":a+"\n"+b}); end(7.6); add({"card":"The Ghost of Production Yet to Come\n\nOpenClaw + OpenShell"}); add({"wait":4500})
json.dump(s,sys.stdout,indent=0)
