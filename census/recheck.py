import json,subprocess as sp,glob,os,sys
n=sys.argv[1]; D=f"/out/{n}"; r=json.load(open(D+"/ages.json")); L=glob.glob("/usr/lib/*/faketime/libfaketime.so.1")[0]
new=sorted(set(sum((r[k][3] for k in r if k!="now"),[]))); T=[x.split(" ",1)[1] for x in new if "::" in x and "BEGIN CERT" not in x][:6]
def go(d):
    e=dict(os.environ,PATH=D+"/v/bin:"+os.environ["PATH"],LD_PRELOAD=L,FAKETIME=f"@{d} 12:00:00",FAKETIME_DONT_FAKE_MONOTONIC="1",PYTHONDONTWRITEBYTECODE="1",HOME="/tmp")
    if n=="tornado": c=[D+"/v/bin/python","-m","tornado.test","tornado.test.log_test","tornado.test.simple_httpclient_test"]
    else: c=[D+"/v/bin/python","-m","pytest","-q","--tb=line","-p","no:cacheprovider","-o","addopts=","-o","filterwarnings=",*T]
    p=sp.run(c,cwd=D+"/src",env=e,capture_output=True,text=True,timeout=100,errors="replace"); o=(p.stdout+p.stderr).strip().splitlines(); return o[-1][:90], [l[:230] for l in o if "Error" in l or l.startswith("FAIL:")][-2:]
print("##",n,T[:3])
for d in ("2026-12-22","2026-12-22","2027-12-24","2030-12-24","2037-12-24","2037-12-24"): print(d,*go(d))
