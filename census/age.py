# age.py REPO_DIR: run the project's own tests at several dates, network off; report failures that only the future has
import subprocess,sys,os,re,json,glob,time
n=sys.argv[1]; D=f"/out/{n}"; S=f"{D}/src"; L=glob.glob("/usr/lib/*/faketime/libfaketime.so.1")[0]
tests=next((t for t in ("tests","test","testing",n.replace("-","_")+"/tests",n) if os.path.isdir(f"{S}/{t}")),".")
def run(date,only=None):
    e=dict(os.environ,PATH=f"{D}/v/bin:"+os.environ["PATH"],LD_PRELOAD=L,FAKETIME=f"@{date} 12:00:00",FAKETIME_DONT_FAKE_MONOTONIC="1",PYTHONDONTWRITEBYTECODE="1",HOME="/tmp")
    if n=="django": c=[f"{D}/v/bin/python","tests/runtests.py","--parallel","2","utils_tests","auth_tests","sessions_tests","signing","humanize_tests","admin_widgets","timezones","schema","mail"]
    elif n=="twisted": c=[f"{D}/v/bin/trial","twisted.internet.test.test_tls","twisted.test.test_sslverify","twisted.test.test_ssl","twisted.web"]
    elif n=="tornado": c=[f"{D}/v/bin/python","-m","tornado.test"]
    else: c=[f"{D}/v/bin/python","-m","pytest","-q","--tb=no","-rfE","-p","no:cacheprovider","-o","addopts=","-o","filterwarnings=","--timeout=20",*(only or [tests])]
    t=time.time()
    try: r=subprocess.run(c,cwd=S,env=e,capture_output=True,text=True,timeout=280,errors="replace"); o=r.stdout+r.stderr
    except subprocess.TimeoutExpired as x: o=((x.stdout or b"").decode(errors="replace"))+"\nTIMEOUT"
    f=set(re.sub(r" - .*","",l).strip() for l in o.splitlines() if re.match(r"(FAILED|ERROR|FAIL|ERROR:|\[FAIL\]|\[ERROR\])[ :]",l))
    open(f"{D}/run-{date}.log","w").write(o); L2=o.strip().splitlines(); m=[l for l in L2 if re.search(r"\d+ passed|^OK|^FAILED \(|successes=\d",l)]; return f,(m or L2 or [""])[-1][:120], round(time.time()-t)
res={}
base,tail,s=run("2026-12-22"); res["now"]=[len(base),tail,s]
for d in ("2027-12-24","2030-12-24","2037-12-24"):
    f,tail,s=run(d); new=sorted(f-base); res[d]=[len(new),tail,s,new[:12]]
json.dump(res,open(f"{D}/ages.json","w"),indent=1); ok=lambda t: bool(re.search(r"\d+ passed|^OK|successes=\d|Ran \d+",t)); valid=ok(res["now"][1]); print("VALID" if valid else "INVALID",n,"|"," | ".join(f"{k}: +{v[0]} [{v[1][:70]}]" for k,v in res.items()))
