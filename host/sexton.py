#!/usr/bin/env python3
"""The sexton. Runs on the host, outside every sandbox, and is the only thing that can send anyone to the future.
  sexton.py visit  --dates D [D..] [--repair PATH] [--jobs]     a trip, in a new sandbox with no network
  sexton.py bury   --died D --last-good D --cause TEXT          rebuild from the original image, confirm, engrave
  sexton.py save   --repair PATH --died D --until D --summary T [--next-death D] rebuild, apply the repair, confirm, move the date
Every sandbox is created from the original image and deleted afterwards. --repair names a directory in OpenClaw's workshop."""
import argparse,subprocess as sp,json,os,sys,time,re,fcntl,uuid,datetime as dt,tempfile,hashlib
B=os.path.expanduser("~/ghost"); G=B+"/graveyard"; IMG=os.environ.get("GHOST_IMAGE","ghost/patient:2"); os.makedirs(G+"/repairs",exist_ok=True)
os.environ["PATH"]="/opt/homebrew/bin:"+os.environ["PATH"]
PATIENTS={"shop":{"name":"Fezziwig Toys","patient":"Invoice Ninja v5.14.1","probe":"/opt/patient/probe.py"},
 "requests":{"name":"Requests\u2019 tests","patient":"psf/requests, commit 76dfda3","probe":"/opt/requests/probe.py"}}; WHO="shop"
def sh(*a,t=60): return sp.run(a,capture_output=True,text=True,timeout=t,stdin=sp.DEVNULL,errors="replace")
def event(k,**v):
    with open(G+"/events.jsonl","a") as f: f.write(json.dumps({"t":round(time.time(),2),"kind":k,**v})+"\n")
def fail(m): event("refused",why=m); print(json.dumps({"ok":False,"why":m})); sys.exit(0)
def day(s):
    try: d=dt.date.fromisoformat(s)
    except ValueError: fail(f"{s} is not a date like 2031-12-24")
    if not dt.date(2020,1,1)<=d<=dt.date(2120,1,1): fail(f"{s} is outside 2020 to 2120")
    return s
def workshop():
    r=json.loads(sh("openclaw","sandbox","list","--json").stdout)["containers"]
    r=[c for c in r if c["sessionKey"].startswith("agent:ghost")]
    if not r: fail("OpenClaw's workshop sandbox isn't running yet; run any command first")
    return max(r,key=lambda c:c["lastUsedAtMs"])["containerName"]
def fetch(path):
    path=os.path.normpath(path if path.startswith("/") else "/sandbox/"+path)
    if not path.startswith("/sandbox/") or path=="/sandbox": fail("the repair must be a directory under /sandbox")
    d=tempfile.mkdtemp(prefix="repair-",dir=G+"/repairs"); r=sh("openshell","sandbox","download",workshop(),path,d+"/repair",t=180)
    x=d+"/repair"
    if os.path.isdir(x+"/"+os.path.basename(path)): x+="/"+os.path.basename(path)
    if r.returncode or not os.path.isfile(x+"/repair.sh"): fail("couldn't fetch a repair.sh from "+path+": "+(r.stderr or r.stdout)[-200:])
    n=sum(os.path.getsize(os.path.join(a,f)) for a,_,fs in os.walk(x) for f in fs if not os.path.islink(os.path.join(a,f)))
    if n>400e6: fail("the repair is over 400 MB")
    return x,hashlib.sha256(open(x+"/repair.sh","rb").read()).hexdigest()[:12],n
WALL=re.compile(r"^\[(\d+\.\d+)\].*NET:OPEN \[\w+\] DENIED (\S+?)\(\d+\) -> (\S+):(\d+)")
def trip(dates,repair=None,jobs=False,why="visit"):
    n="future-"+uuid.uuid4().hex[:8]; t0=time.time(); event("depart",id=n,patient=WHO,name=PATIENTS[WHO]["name"],why=why,dates=dates,repair=bool(repair))
    try:
        r=sh("openshell","sandbox","create","--name",n,"--from",IMG,"--policy",B+"/host/future.yaml","--no-auto-providers","--detach","--","sleep","1800",t=120)
        if r.returncode: fail("couldn't open the future: "+(r.stderr or r.stdout)[-300:])
        c=["python3",PATIENTS[WHO]["probe"],"--fresh"]+(["--jobs"] if jobs else [])
        if repair:
            u=sh("openshell","sandbox","upload",n,repair,"/sandbox/","--no-git-ignore",t=180)
            if u.returncode: fail("couldn't carry the repair: "+(u.stderr or u.stdout)[-300:])
            c+=["--repair","/sandbox/"+os.path.basename(repair)]
        p=sp.Popen(["openshell","sandbox","exec","-n",n,"--no-tty","--no-login-shell","--",*c,*dates],stdout=sp.PIPE,stderr=sp.PIPE,text=True,stdin=sp.DEVNULL,errors="replace")
        import threading; out=[]; th=threading.Thread(target=lambda: out.append(p.stdout.read())); th.start(); killer=threading.Timer(560,p.kill); killer.start(); err=[]
        for l in p.stderr:
            m=re.match(r"(\d{4}-\d\d-\d\d) (alive|DEAD)",l); err.append(l)
            if m: event("day",id=n,date=m[1],alive=m[2]=="alive")
        th.join(); p.wait(); killer.cancel()
        try: R=json.loads(out[0].strip().splitlines()[-1])
        except Exception: fail("the trip broke: "+("".join(err)+out[0])[-600:])
        time.sleep(0.5); W={}; raw=[]
        for l in sh("openshell","logs",n,"-n","5000").stdout.splitlines():
            m=WALL.match(l)
            if m: raw.append(l); k=(m[3]+":"+m[4],os.path.basename(m[2])); W[k]=W.get(k,0)+1
        os.makedirs(G+"/wall",exist_ok=True); open(f"{G}/wall/{n}.log","w").write("\n".join(raw)+"\n")
        R["stopped_at_the_wall"]=[{"to":k[0],"program":k[1],"attempts":v} for k,v in sorted(W.items(),key=lambda i:-i[1])]
        R["id"]=n; R["seconds"]=round(time.time()-t0,1); event("return",id=n,why=why,days=[{"date":d["date"],"alive":d["alive"],"invoices":d["invoices"]} for d in R["days"]],wall=R["stopped_at_the_wall"],seconds=R["seconds"]); return R
    finally: sh("openshell","sandbox","delete",n)
def stones():
    try: return json.load(open(G+"/stones.json"))
    except FileNotFoundError: return []
def keep(s): json.dump(s,open(G+"/stones.json.n","w"),indent=1); os.replace(G+"/stones.json.n",G+"/stones.json")
def main():
    P=argparse.ArgumentParser(); S=P.add_subparsers(dest="c",required=True)
    v=S.add_parser("visit"); v.add_argument("--dates",nargs="+",required=True); v.add_argument("--repair"); v.add_argument("--jobs",action="store_true")
    b=S.add_parser("bury"); [b.add_argument(x,required=True) for x in ("--died","--last-good","--cause")]
    s=S.add_parser("save"); [s.add_argument(x,required=True) for x in ("--repair","--died","--until","--summary")]; s.add_argument("--next-death")
    [x.add_argument("--patient",choices=list(PATIENTS),default="shop") for x in (v,b,s)]; a=P.parse_args(); global WHO; WHO=a.patient; lock=open(G+"/lock","w"); fcntl.flock(lock,fcntl.LOCK_EX); today=dt.date.today().isoformat()
    if a.c=="visit":
        D=[day(d) for d in a.dates]
        if len(D)>60: fail("at most 60 dates a trip")
        x=fetch(a.repair)[0] if a.repair else None; print(json.dumps({"ok":True,**trip(D,x,a.jobs)}))
    elif a.c=="bury":
        g,d=day(a.last_good),day(a.died)
        if (dt.date.fromisoformat(d)-dt.date.fromisoformat(g)).days!=1: fail("--last-good must be the day before --died; narrow it down first")
        # Two separate trips: a crash after a moving clock and a cold start on the day must both be deaths.
        r=trip([today,g,d],jobs=True,why="burial"); cold=trip([d],jobs=True,why="burial")
        got=[x["alive"] for x in r["days"]]+[cold["days"][0]["alive"]]
        if got!=[True,True,False,False]: fail(f"not confirmed: today {got[0]}, {g} {got[1]}, {d} {got[2]}, {d} from a cold start {got[3]}; expected alive, alive, dead, dead")
        T=stones()
        if any(x["who"]==WHO and x["died"]==d and x["status"]=="buried" for x in T): fail(f"there is already a stone for {d}")
        T.append({"id":len(T)+1,"who":WHO,"name":PATIENTS[WHO]["name"],"patient":PATIENTS[WHO]["patient"],"died":d,"last_good":g,"cause":a.cause[:160],"last_words":cold["days"][0]["last_words"][-300:],"running_words":r["days"][-1]["last_words"][-300:],"confirmed":today,"history":[{"date":d,"cause":a.cause[:160]}],"status":"buried"}); keep(T)
        event("buried",stone=T[-1]["id"],died=d,cause=a.cause[:160]); print(json.dumps({"ok":True,"stone":T[-1]}))
    else:
        d,u=day(a.died),day(a.until); T=stones(); t=next((x for x in reversed(T) if x["who"]==WHO and x["history"][-1]["date"]==d and x["status"]!="saved-past"),None)
        if not t: fail("this death is already spared" if any(x["who"]==WHO and any(h["date"]==d for h in x["history"]) for x in T) else "no gravestone has that date; bury it first")
        if u<=d: fail("--until must be later than the death")
        nx=day(a.next_death) if a.next_death else None
        if nx and (dt.date.fromisoformat(nx)-dt.date.fromisoformat(u)).days!=1: fail("--until must be the day before --next-death; narrow it down first")
        x,h,n=fetch(a.repair); mid=(dt.date.fromisoformat(d)+(dt.date.fromisoformat(u)-dt.date.fromisoformat(d))/2).isoformat()
        r=trip([today,d,mid,u]+([nx] if nx else []),x,True,"rescue"); cold=trip([d,u],x,True,"rescue"); end=trip([nx],x,True,"rescue") if nx else None
        if not all(R["repair"]["records_kept"] and R["repair"]["exit"]==0 for R in (r,cold)): fail(f"the repair failed or changed the shop's records: {r['repair']}")
        got=[i["alive"] for i in r["days"][:4]+cold["days"]]
        if nx and (r["days"][4]["alive"] or end["days"][0]["alive"]): fail(f"{nx} isn't a death: moving clock alive={r['days'][4]['alive']}, cold start alive={end['days'][0]['alive']}")
        if not all(got): fail(f"the repair doesn't hold: {dict(zip([today,d,mid,u,d+' cold',u+' cold'],got))}; repair exit {r['repair']}")
        t["history"].append({"date":nx or u,"dead":bool(nx),"last_good":u,"records":r["repair"]["records"],"last_words":end["days"][0]["last_words"][-300:] if nx else None,"repair":h,"summary":a.summary[:240],"alive_at":[today,d,mid,u]}); t["status"]="spared"; t["spared_until"]=u; keep(T)
        event("spared",stone=t["id"],was=d,until=u,next_death=nx,repair=h,summary=a.summary[:240]); print(json.dumps({"ok":True,"stone":t}))
if __name__=="__main__": main()
