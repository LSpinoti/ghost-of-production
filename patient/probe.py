#!/usr/bin/env python3
"""Live in one or more dates, using the shop the way its owner would. Prints one JSON object.
probe.py [--fresh] [--repair DIR] [--jobs] DATE [DATE ...]
The clock is one file shared by the database, the web server and the scheduled jobs, so time moves under a running system."""
import sys,os,subprocess as sp,json,time,glob,shutil,urllib.request as U,urllib.error,socket,re,argparse
P=argparse.ArgumentParser(); P.add_argument("--fresh",action="store_true"); P.add_argument("--repair"); P.add_argument("--jobs",action="store_true"); P.add_argument("dates",nargs="+"); A=P.parse_args()
H="/sandbox"; CLOCK="/tmp/clock"; L=glob.glob("/usr/lib/*/faketime/libfaketime.so.1")[0]
REAL=dict(os.environ); FAKE=dict(REAL,LD_PRELOAD=L,FAKETIME_TIMESTAMP_FILE=CLOCK,FAKETIME_NO_CACHE="1",FAKETIME_DONT_FAKE_MONOTONIC="1",DATA=H+"/db")
def clock(d,t="08:00:00"):
    open(CLOCK+".n","w").write(f"@{d} {t}\n"); os.replace(CLOCK+".n",CLOCK)
def sh(c,t=60,env=FAKE,cwd=H):
    try: r=sp.run(c,shell=isinstance(c,str),capture_output=True,text=True,timeout=t,env=env,cwd=cwd,errors="replace"); return r.returncode,(r.stdout+r.stderr).strip()
    except sp.TimeoutExpired as e: return 124,"timed out after %ds"%t
def stop():
    sh("pkill -f 'php -S 127.0.0.1:8000'; pkill -x mariadbd; for i in $(seq 80); do pgrep -x mariadbd >/dev/null || break; sleep 0.1; done; pkill -9 -x mariadbd; rm -f /tmp/patient-db.sock",20,REAL)
def reset():
    stop()
    for x in ("app","db","bin"): shutil.rmtree(f"{H}/{x}",ignore_errors=True)
    for x in ("app","db"): sh(["cp","-r","--reflink=auto",f"/opt/patient/{x}",f"{H}/{x}"],120,REAL)
def dbsh(): return H+"/db.sh" if os.path.exists(H+"/db.sh") else "/opt/patient/db.sh"
def q(s):
    r,o=sh(["mariadb","--no-defaults","-uninja","-pninja","-h127.0.0.1","ninja","-Nse",s],10); return o if r==0 else None
def http(m,p,b=None,tok=None,t=25):
    h={"Content-Type":"application/json","Accept":"application/json","X-Requested-With":"XMLHttpRequest"}
    if tok: h["X-API-TOKEN"]=tok
    try:
        with U.urlopen(U.Request("http://127.0.0.1:8000"+p,json.dumps(b).encode() if b is not None else None,h,method=m),timeout=t) as r: return r.status,json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:300]
    except Exception as e: return 0,str(e)[:300]
def up():
    r,o=sh(["bash",dbsh(),"start"],30)
    try: socket.create_connection(("127.0.0.1",8000),1).close()
    except OSError:
        sp.Popen("exec php -S 127.0.0.1:8000 -t public public/index.php >/tmp/web.log 2>&1",shell=True,cwd=H+"/app",env=dict(FAKE,PHP_CLI_SERVER_WORKERS="2"),start_new_session=True,stdin=sp.DEVNULL)
        for _ in range(50):
            try: socket.create_connection(("127.0.0.1",8000),1).close(); break
            except OSError: time.sleep(0.1)
    return r,o
def rows():
    sh(["bash",dbsh(),"start"],40); r={t:q(f"select count(*) from {t}") for t in ("clients","invoices","recurring_invoices","payments","users","companies")}
    r["total billed"]=q("select sum(amount) from invoices"); return r
def live(d):
    t0=time.time(); clock(d); c=[]; ok=lambda n,g,note="": (c.append({"check":n,"ok":bool(g),"note":str(note)[:300]}),g)[1]
    r,o=up(); now=q("select now()"); ok("database answers",now,now or (o or tail("/tmp/patient-db.log",3)))
    s,b=http("POST","/api/v1/login",{"email":"ebenezer@fezziwig.example","password":"humbug-humbug"}); tok=None
    if s==200:
        try: tok=b["data"][0]["token"]["token"]
        except Exception: pass
    ok("owner can log in",tok,s if tok else f"HTTP {s} {b if isinstance(b,str) else ''}")
    if tok:
        s,b=http("GET","/api/v1/clients?per_page=1",tok=tok); cid=b["data"][0]["id"] if s==200 else None; ok("customer list loads",cid,s if cid else b)
        s,b=http("POST","/api/v1/invoices",{"client_id":cid,"date":d,"line_items":[{"product_key":"TRAIN","notes":"Toy train","cost":25,"quantity":1}]},tok); iid=b["data"]["id"] if s==200 else None; ok("a new invoice can be made",iid,s if iid else b)
        if iid:
            s,b=http("GET",f"/api/v1/invoices/{iid}",tok=tok); g=s==200 and b["data"]["date"]==d and float(b["data"]["amount"])==25; ok("the invoice reads back correctly",g,(b["data"]["date"],b["data"]["amount"],b["data"].get("created_at")) if s==200 else b)
    if A.jobs:
        r,o=sh("php artisan schedule:run",90,cwd=H+"/app"); bad=[l.strip()[:200] for l in o.splitlines() if "FAIL" in l]; ok("the nightly jobs run",r==0 and not bad,"; ".join(bad) or ("exit %d"%r if r else "ok"))
    # The database can outlive the checks by a second or two and then crash, so look again before calling the day alive.
    still=[]
    for _ in range(3): time.sleep(0.7); still.append(q("select now()") is not None)
    ok("database still answers afterwards",all(still),still)
    x={"date":d,"alive":all(i["ok"] for i in c),"checks":c,"invoices":q("select count(*) from invoices"),"seconds":round(time.time()-t0,1)}
    if not x["alive"]: x["logs"]={"database":grep("/tmp/patient-db.log",r"\[ERROR\]|got signal|[Ss]hutdown",6) or tail("/tmp/patient-db.log",6),"web":tail("/tmp/web.log",4),"app":applog()}
    if not x["alive"]: x["last_words"]=re.sub(r"^.*\]\s*|\s*;?\s*$","",(x["logs"]["database"].splitlines() or [""])[-1])
    return x
def tail(f,n):
    try: return "\n".join(l[:300] for l in open(f,errors="replace").read().splitlines()[-n:])
    except OSError: return ""
def grep(f,p,n):
    try: return "\n".join([l[:300] for l in open(f,errors="replace").read().splitlines() if re.search(p,l)][-n:])
    except OSError: return ""
def applog():
    f=sorted(glob.glob(H+"/app/storage/logs/*.log"),key=os.path.getmtime)
    return [l[:400] for l in (open(f[-1],errors="replace").read().splitlines() if f else []) if re.match(r"\[\d{4}-",l) and "ERROR" in l][-4:]
if A.fresh or not os.path.isdir(H+"/app"):
    if os.path.exists(H+"/db.sh"): os.remove(H+"/db.sh")
    reset()
out={"repair":None}
if A.repair:
    clock(time.strftime("%Y-%m-%d")); before=rows(); stop(); r,o=sh(["bash",os.path.join(A.repair,"repair.sh")],280,dict(REAL,HOME=H),A.repair); out["repair"]={"exit":r,"output":o[-1500:]}; stop(); after=rows(); stop(); out["repair"].update(records=after,records_kept=before==after and None not in before.values(),**({} if before==after else {"records_before":before}))
out["days"]=[]
for d in A.dates:
    out["days"].append(live(d)); print(f"{d} {'alive' if out['days'][-1]['alive'] else 'DEAD'}",file=sys.stderr,flush=True)
stop(); print(json.dumps(out))
