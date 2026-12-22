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
bury=next(e for e in A if e["kind"]=="buried"); save=next(e for e in A if e["kind"]=="spared")
def thin(t,must,n):
    d=t[1:-1]; k=max(1,len(d)//n); return [e for i,e in enumerate(d) if i%k==0 or e["date"] in must]
# the unrepaired trip that saw the death and sent the most
first=max((t for t in trips(A) if not t[0]["repair"] and any(d["date"]==bury["died"] and not d["alive"] for d in t[1:-1])),key=lambda t:sum(w["attempts"] for w in t[-1]["wall"]))
fixed=max((t for t in trips(A) if t[0]["repair"] and t[0]["why"]=="visit"),key=len)
end=next((i for i,e in enumerate(first) if e["kind"]=="day" and e["date"]==bury["died"]),len(first)-2); first=first[:end+1]+[first[-1]]
add({"eval":"document.querySelector('#yard').replaceChildren()"}); add({"card":"“Our billing system runs fine today.\nHow long will it live, and can you change that?”","wait":4200}); add({"card":""})
add({"event":first[0]}); add({"say":"OpenClaw sends a sealed copy into the future.","wait":2200})
D=thin(first,{bury["last_good"] if "last_good" in bury else "",bury["died"]},7)
for e in D: add({"event":e})
add({"say":"The software hasn't changed. Only the clock has.","wait":3600})
add({"say":"It believes it's 2038, so it tries to email its customers. OpenShell stops every attempt."}); add({"event":first[-1]}); add({"wait":4200})
W=open(f"{sys.argv[1]}/wall/{first[0]['id']}.log").read().splitlines(); pick=[l for l in W if ":587" in l][:7]+[l for l in W if ":443" in l][:2]
f=lambda l:re.sub(r"^\[[\d.]+\] \[sandbox\] \[OCSF \] \[ocsf\] ","",html.escape(l)).replace("DENIED","<b>DENIED</b>")
add({"say":"","log":"<h2>OpenShell\u2019s own log from this trip</h2>"+"\n".join(re.sub(r"-&gt; (\S+)",r"-&gt; <i>\1</i>",f(l)) for l in pick),"wait":5200}); add({"log":""}); add({"wait":500})
add({"say":"The sexton rebuilds it from scratch, checks the claim, and only then raises a stone."}); add({"event":bury}); add({"wait":2600}); add({"say":"","eval":"document.body.classList.add('near')","wait":6500}); add({"eval":"document.body.classList.remove('near')","wait":1500})
add({"say":"“Assure me that I yet may change these shadows you have shown me, by an altered life!”","wait":4200})
add({"say":"\u201cNow I\u2019ll test the repair on a fresh copy, through 2038 and up to the new limit in February 2106.\u201d","wait":3800}); add({"say":"It goes back, carrying the repair."}); add({"event":fixed[0]}); add({"wait":1200})
for e in thin(fixed,{bury["died"],save["until"],save.get("next_death")},7):
    add({"event":e})
    if e["date"]==bury["died"]: add({"say":"The same morning. The lights stay on.","wait":3200}); add({"say":""})
no=[e for e in A if e["kind"]=="refused" and "isn't a death" in e["why"]]
if no: add({"say":"The Ghost claims a new death date. The sexton checks, and refuses it."}); add({"event":no[-1]}); add({"wait":4800})
add({"say":""}); add({"event":save}); add({"eval":"document.body.classList.add('near')","wait":5500}); add({"eval":"document.body.classList.remove('near')","wait":1500})
q=[e for e in B if e["kind"] in("buried","spared")]
add({"card":"“Nobody will still run that in 2038.”","wait":3200}); add({"eval":"document.querySelector('#sign').textContent='Requests’ tests';document.querySelector('#pile').replaceChildren();document.querySelector('#tally').replaceChildren();document.querySelector('#state').textContent=''"})
add({"card":"","say":"Then try the test suite of requests, a popular Python library. It dies in eight weeks: a test certificate expires."}); add({"event":q[0]}); add({"wait":5000})
add({"say":"The Ghost fixed that one too. No code or tests were changed."}); add({"event":q[1]}); add({"wait":5000})
add({"card":"The Ghost of Production Yet to Come\n\nOpenClaw + OpenShell","say":"","wait":4500})
json.dump(s,sys.stdout,indent=0)
