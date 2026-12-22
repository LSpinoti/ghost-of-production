#!/usr/bin/env python3
"""Run the test suite of psf/requests on one or more dates. Prints one JSON object. Same options as the shop's probe.
Alive means: every test that passes today passes on that date. Tests that already fail today inside the sealed sandbox are listed in offline.json and skipped."""
import sys,os,subprocess as sp,json,time,glob,shutil,re,argparse,hashlib
P=argparse.ArgumentParser(); P.add_argument("--fresh",action="store_true"); P.add_argument("--repair"); P.add_argument("--jobs",action="store_true"); P.add_argument("dates",nargs="+"); A=P.parse_args()
S="/sandbox/requests"; O="/opt/requests"; L=glob.glob("/usr/lib/*/faketime/libfaketime.so.1")[0]
ENV={k:v for k,v in os.environ.items() if "proxy" not in k.lower() and k not in("SSL_CERT_FILE","REQUESTS_CA_BUNDLE","CURL_CA_BUNDLE")}; ENV.update(HOME="/sandbox",PYTHONPATH=S+"/src",PYTHONDONTWRITEBYTECODE="1")
OFFLINE=json.load(open(O+"/offline.json")) if os.path.exists(O+"/offline.json") else []
def live(d):
    t=time.time(); c=[O+"/venv/bin/python","-m","pytest","-q","--tb=short","-rfE","-n","4","-p","no:cacheprovider","--timeout=20","tests",*[x for i in OFFLINE for x in("--deselect",i)]]
    try: r=sp.run(c,cwd=S,env=dict(ENV,LD_PRELOAD=L,FAKETIME=f"@{d} 08:00:00",FAKETIME_DONT_FAKE_MONOTONIC="1"),capture_output=True,text=True,timeout=240,errors="replace"); o,rc=r.stdout+r.stderr,r.returncode
    except sp.TimeoutExpired: o,rc="timed out",124
    bad=sorted({re.sub(r"^(FAILED|ERROR) (\S+).*",r"\2",l) for l in o.splitlines() if re.match(r"(FAILED|ERROR) tests",l)}); m=re.findall(r"^.*\d+ passed.*$",o,re.M); x={"date":d,"alive":rc==0 and bool(m),"checks":[{"check":"every test that passes today still passes","ok":rc==0,"note":m[-1] if m else o[-200:]}],"failed_tests":bad[:20],"invoices":None,"seconds":round(time.time()-t,1)}
    if not x["alive"]:
        e=[l[:300] for l in o.splitlines() if re.match(r"E  ",l)]; x["logs"]={"tests":"\n".join(e[-12:])}; w=re.findall(r"(?:alert |verify failed: )([a-z][a-z ]+)",o); x["last_words"]=w[-1].strip() if w else (e[-1][1:].strip() if e else "")
    return x
def records():
    h=hashlib.sha256(); n=0
    for f in sorted(glob.glob(S+"/src/**/*.py",recursive=True)+glob.glob(S+"/tests/**/*.py",recursive=True)+[S+"/pyproject.toml",S+"/setup.py"]):
        b=open(f,"rb").read(); h.update(f.encode()+b); n+=1
    return {"code files":n,"code fingerprint":h.hexdigest()[:16]}
if A.fresh or not os.path.isdir(S): shutil.rmtree(S,ignore_errors=True); shutil.copytree(O+"/src",S,symlinks=True)
out={"repair":None}
if A.repair:
    b=records()
    try: r=sp.run(["bash",os.path.join(A.repair,"repair.sh")],cwd=A.repair,env=ENV,capture_output=True,text=True,timeout=280,errors="replace"); rc,o=r.returncode,r.stdout+r.stderr
    except sp.TimeoutExpired: rc,o=124,"timed out"
    a=records(); out["repair"]={"exit":rc,"output":o[-1500:],"records":a,"records_kept":a==b}
out["days"]=[]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as pool: # each date is an independent run, so two can go at once
    for x in pool.map(live,A.dates): out["days"].append(x); print(f"{x['date']} {'alive' if x['alive'] else 'DEAD'}",file=sys.stderr,flush=True)
print(json.dumps(out))
