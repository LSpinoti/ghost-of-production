## You

Next patient: the test suite of the Python library requests. It all passes today. How long will it live, and can you change that?

## The Ghost

I'll read the ghost skill first, then look over the patient.

**exec**

~~~~js
const s = await skills.read("ghost"); text(typeof s==="string"?s:(s.content??JSON.stringify(s))); const r = await exec({command:"pwd; ls -la; ls -la * | head -80"}); json(r); for (const t of [ghost_visit,ghost_bury,ghost_save]) json(await t.describe());
~~~~

<details><summary>Result</summary>

~~~~
Skill location: /sandbox/.openclaw/sandbox-skills/skills/ghost/SKILL.md
Resolve relative resource paths from the directory containing this SKILL.md.

---
name: ghost
description: Find the day a piece of software dies by taking a sealed copy into the future, prove why, repair it and prove the repair. Use for any request about how long software will live, future failures, time bombs, or "show me its grave".
---

# Haunting

There are two patients. Every tool takes `patient`: `shop` (default) or `requests`.

**shop:** a real, unmodified install in `/opt/patient` (read-only): `app/` is the software, `db/` its data, `db.sh` starts its database, `env.sh` is how it was configured, `probe.py` is the health check used on every trip. Read these first.

**requests:** the unmodified test suite of the Python library psf/requests in `/opt/requests` (read-only): `src/` is the checkout, `venv/` its Python, `probe.py` the health check. Alive means every test that passes today still passes. A death here is a death of the *tests*, not of the library or of anyone's app; always say so.

## 1. Find the death
- `ghost_visit` takes up to 60 dates and visits them in order with one moving clock, in a brand-new sandbox with no network. A trip costs a few seconds per date.
- Look widely first (decades), then halve the gap until you have the last good day and the first dead day, one day apart.
- Don't assume the cause. Software can die, recover and die again. Leap days, year ends and certificate dates ar
[... 6,133 more characters]
~~~~
</details>

## The Ghost

No earlier notes exist. I'll examine the patient and take a first wide look ahead.

**exec**

~~~~js
text((await exec({command:["cd /opt/requests; ls -la . src src/tests; cat probe.py; cd src; git log -1 2>/dev/null | head -5","find tests -type l -exec ls -l {} +","find tests -type f | grep -iE 'cert|pem|key|crt|csr|cnf|srl|Makefile'","for f in $(find tests -name '*.pem' -o -name '*.crt'); do echo == $f; openssl x509 -in $f -noout -subject -issuer -dates -ext subjectAltName 2>&1; done","grep -rnE 'datetime|time\\.|20[2-9][0-9]|expire' tests/*.py | head -60","/opt/requests/venv/bin/python -m pip list 2>/dev/null; /opt/requests/venv/bin/python -V; openssl version"].join("\n")})).content?.map?.(x=>x.text).join("\n") ?? "see below");
~~~~

**exec**

~~~~js
return await ghost_visit({patient:"requests",dates:["2026-12-22","2027-06-01","2028-02-29","2029-01-01","2031-01-01","2034-01-01","2037-01-01","2038-01-20","2045-01-01","2060-01-01"]});
~~~~

<details><summary>Result</summary>

~~~~
see below
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": null, "days": [{"date": "2026-12-22", "alive": true, "checks": [{"check": "every test that passes today still passes", "ok": true, "note": "609 passed, 15 skipped, 1 xfailed, 18 warnings in 21.25s"}], "failed_tests": [], "invoices": null, "seconds": 21.5}, {"date": "2027-06-01", "alive": false, "checks": [{"check": "every test that passes today still passes", "ok": false, "note": "1 failed, 608 passed, 15 skipped, 1 xfailed, 18 warnings in 20.50s"}], "failed_tests": ["tests/test_requests.py::TestPreparingURLs::test_different_connection_pool_for_mtls_settings"], "invoices": null, "seconds": 20.7, "logs": {"tests": "E   urllib3.exceptions.MaxRetryError: HTTPSConnectionPool(host='localhost', port=36957): Max retries exceeded with url: / (Caused by SSLError(SSLError(1, '[SSL: SSLV3_ALERT_CERTIFICATE_EXPIRED] sslv3 alert certificate expired (_ssl.c:2571)')))\nE   requests.exceptions.SSLError: HTTPSConnectionPool(host='localhost', port=36957): Max retries exceeded with url: / (Caused by SSLError(SSLError(1, '[SSL: SSLV3_ALERT_CERTIFICATE_EXPIRED] sslv3 alert certificate expired (_ssl.c:2571)')))"}, "last_words": "certificate expired"}, {"date": "2028-02-29", "alive": false, "checks": [{"check": "every test that passes today still passes", "ok": false, "note": "1 failed, 608 passed, 15 skipped, 1 xfailed, 18 warnings in 20.60s"}], "failed_tests": ["tests/test_requests.py::TestPreparingURLs::test_different_connection_pool_for_mtls_settings"], "invoices": null, 
[... 8,888 more characters]
~~~~
</details>

## The Ghost

It dies before June 2027, of an expired certificate. My inspection printed in the wrong shape, so I'll run it again to see the files.

**exec**

~~~~js
const r=await exec({command:["cd /opt/requests; ls -la . src; cat probe.py; cd src","ls -lR tests/certs; find tests/certs -type l -exec readlink -f {} +","for f in $(find tests -name '*.pem' -o -name '*.crt'); do echo == $f; openssl x509 -in $f -noout -subject -issuer -serial -dates -ext subjectAltName,basicConstraints,keyUsage,extendedKeyUsage 2>&1; done","find tests/certs -type f \\( -name 'Makefile' -o -name '*.cnf' -o -name 'README*' -o -name '*.srl' \\) -exec sh -c 'echo \"## $1\"; cat $1' _ {} \\;","grep -n 'certs/' -r tests/*.py tests/testserver","grep -n 'def test_different_connection_pool' -A48 tests/test_requests.py","openssl version"].join("\n")}); text(typeof r==="string"?r:(r.output??r.aggregated??r.stdout??JSON.stringify(r)));
~~~~

<details><summary>Result</summary>

~~~~
.:
total 24
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:35 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:30 ..
-rw-r--r-- 1 root    root     501 Dec 22 20:32 offline.json
-rw-r--r-- 1 root    root    3229 Dec 22 20:34 probe.py
drwxr-xr-x 8 sandbox sandbox 4096 Dec 22 20:34 src
drwxr-xr-x 5 sandbox sandbox 4096 Dec 22 20:34 venv

src:
total 168
drwxr-xr-x 8 sandbox sandbox  4096 Dec 22 20:34 .
drwxr-xr-x 1 sandbox sandbox  4096 Dec 22 20:35 ..
-rw-r--r-- 1 sandbox sandbox    33 Dec 22 20:34 .coveragerc
drwxr-xr-x 8 sandbox sandbox  4096 Dec 22 20:34 .git
-rw-r--r-- 1 sandbox sandbox   234 Dec 22 20:34 .git-blame-ignore-revs
drwxr-xr-x 4 sandbox sandbox  4096 Dec 22 20:34 .github
-rw-r--r-- 1 sandbox sandbox   321 Dec 22 20:34 .gitignore
-rw-r--r-- 1 sandbox sandbox   484 Dec 22 20:34 .pre-commit-config.yaml
-rw-r--r-- 1 sandbox sandbox   738 Dec 22 20:34 .readthedocs.yaml
-rw-r--r-- 1 sandbox sandbox  8025 Dec 22 20:34 AUTHORS.rst
-rw-r--r-- 1 sandbox sandbox 64563 Dec 22 20:34 HISTORY.md
-rw-r--r-- 1 sandbox sandbox 10142 Dec 22 20:34 LICENSE
-rw-r--r-- 1 sandbox sandbox   126 Dec 22 20:34 MANIFEST.in
-rw-r--r-- 1 sandbox sandbox   834 Dec 22 20:34 Makefile
-rw-r--r-- 1 sandbox sandbox    38 Dec 22 20:34 NOTICE
-rw-r--r-- 1 sandbox sandbox  2906 Dec 22 20:34 README.md
drwxr-xr-x 8 sandbox sandbox  4096 Dec 22 20:34 docs
drwxr-xr-x 2 sandbox sandbox  4096 Dec 22 20:34 ext
-rw-r--r-- 1 sandbox sandbox  3404 Dec 22 20:34 pyproject.toml
-rw-r--r-- 1 sandbox sandbox    93 Dec 22 2
[... 19,208 more characters]
~~~~
</details>

## The Ghost

The killer is `tests/certs/mtls/client/client.pem`, which expires on 17 February 2027. I'll confirm the exact day, then ask the sexton to check my claim.

**exec**

~~~~js
const v=await ghost_visit({patient:"requests",dates:["2026-12-31","2027-01-01","2027-02-01","2027-02-16","2027-02-17"]});
const days=(v.days?v:(typeof v==="string"?JSON.parse(v):v)).days; json(days?days.map(d=>[d.date,d.alive,d.failed_tests]):v);
if(days && days.slice(0,4).every(d=>d.alive) && !days[4].alive) return await ghost_bury({patient:"requests",died:"2027-02-17",last_good:"2027-02-16",cause:"The test suite's client certificate, client.pem, expires after two years."});
return "not buried";
~~~~

**exec**

~~~~js
const sh=`set -eu
R=<redacted>; C=<redacted>; rm -rf $R; mkdir -p $R/files; cd $R/files
L=$(ls /usr/lib/*/faketime/libfaketime.so.1 | head -1)
# Backdated to the originals' day so the certificates are already valid today; same keys, names and requests.
f() { LD_PRELOAD=$L FAKETIME="@2025-02-17 00:38:23" openssl "$@"; }
f req -x509 -sha256 -days 36500 -key $C/expired/ca/ca-private.key -out ca.crt -config $C/expired/ca/ca.cnf
f x509 -req -CA ca.crt -CAkey $C/expired/ca/ca-private.key -in $C/valid/server/server.csr -out server.pem -extfile $C/valid/server/cert.cnf -extensions v3_ca -days 36500 -set_serial 0x4F36C3A7E075BA6452D10EEB81E7F189FF489B84
f x509 -req -CA ca.crt -CAkey $C/expired/ca/ca-private.key -in $C/mtls/client/client.csr -out client.pem -days 36500 -set_serial 0x4F36C3A7E075BA6452D10EEB81E7F189FF489B85
openssl x509 -in ca.crt >> server.pem; openssl x509 -in ca.crt >> client.pem
echo 4F36C3A7E075BA6452D10EEB81E7F189FF489B85 > ca.srl
cat > $R/repair.sh <<'EOF'
#!/usr/bin/env bash
# Renew the test certificates. Same keys and names; the deliberately expired server certificate stays expired.
set -eu
T=<redacted>
cp files/ca.crt $T/expired/ca/ca.crt
cp files/ca.srl $T/expired/ca/ca.srl
cp files/server.pem $T/valid/server/server.pem
cp files/client.pem $T/mtls/client/client.pem
openssl verify -CAfile $T/expired/ca/ca.crt $T/valid/server/server.pem $T/mtls/client/client.pem
EOF
for x in ca.crt server.pem client.pem; do echo == $x; openssl x509 -in $x -noout -subject -serial -dates; done
openssl verify -CAfile ca.crt server.pem client.pem
openssl verify -CAfile ca.crt $C/expired/server/server.pem || echo 'expired cert still expired (good)'
for p in "server.pem $C/valid/server/server.key" "client.pem $C/mtls/client/client.key"; do set -- $p; [ "$(openssl x509 -in $1 -noout -pubkey)" = "$(openssl pkey -in $2 -pubout)" ] && echo "$1 matches key"; done
date; ls -l $R $R/files`;
return await exec({command:sh});
~~~~

<details><summary>Result</summary>

~~~~
[["2026-12-31",true,[]],["2027-01-01",true,[]],["2027-02-01",true,[]],["2027-02-16",true,[]],["2027-02-17",false,["tests/test_requests.py::TestPreparingURLs::test_different_connection_pool_for_mtls_settings"]]]
{"ok": true, "stone": {"id": 1, "who": "requests", "name": "Requests\u2019 tests", "patient": "psf/requests, commit 76dfda3", "died": "2027-02-17", "last_good": "2027-02-16", "cause": "The test suite's client certificate, client.pem, expires after two years.", "last_words": "certificate expired", "running_words": "certificate expired", "confirmed": "2026-12-22", "history": [{"date": "2027-02-17", "cause": "The test suite's client certificate, client.pem, expires after two years."}], "status": "buried"}}
~~~~
</details>

<details><summary>Result</summary>

~~~~
Certificate request self-signature ok
subject=C = US, ST = DE, O = Python Software Foundation, OU = python-requests, CN = localhost
Certificate request self-signature ok
subject=C = US, ST = DE, O = Python Software Foundation, OU = python-requests, CN = requests
== ca.crt
subject=C = US, O = Python Software Foundation, OU = python-requests, CN = Self-Signed Root CA
serial=<redacted>
notBefore=Feb 17 00:38:23 2025 GMT
notAfter=Jan 24 00:38:23 2125 GMT
== server.pem
subject=C = US, ST = DE, O = Python Software Foundation, OU = python-requests, CN = localhost
serial=<redacted>
notBefore=Feb 17 00:38:23 2025 GMT
notAfter=Jan 24 00:38:23 2125 GMT
== client.pem
subject=C = US, ST = DE, O = Python Software Foundation, OU = python-requests, CN = requests
serial=<redacted>
notBefore=Feb 17 00:38:23 2025 GMT
notAfter=Jan 24 00:38:23 2125 GMT
server.pem: OK
client.pem: OK
C = US, ST = DE, O = Python Software Foundation, OU = python-requests, CN = localhost
error 10 at 0 depth lookup: certificate has expired
error /opt/requests/src/tests/certs/expired/server/server.pem: verification failed
expired cert still expired (good)
server.pem matches key
client.pem matches key
Tue Dec 22 20:38:31 UTC 2026
/sandbox/repair-certs:
total 8
drwxr-xr-x 2 sandbox sandbox 4096 Dec 22 20:38 files
-rw-r--r-- 1 sandbox sandbox  435 Dec 22 20:38 repair.sh

/sandbox/repair-certs/files:
total 16
-rw-r--r-- 1 sandbox sandbox 1326 Dec 22 20:38 ca.crt
-rw-r--r-- 1 sandbox sandbox   41 Dec 22 20:38 ca.srl
-rw-r--r
[... 107 more characters]
~~~~
</details>

## The Ghost

The stone is raised. Now I'll take the repaired suite forward, as far as the new certificates reach.

**exec**

~~~~js
const v=await ghost_visit({patient:"requests",repair:"/sandbox/repair-certs",dates:["2026-12-22","2027-02-17","2028-02-29","2032-01-01","2038-01-18","2038-01-19","2038-01-20","2044-11-04","2045-03-25","2050-01-01","2060-01-01","2075-01-01","2090-01-01","2100-03-01","2106-02-06","2106-02-08","2115-01-01","2125-01-23","2125-01-24"]});
json({repair:v.repair,days:v.days?.map(d=>[d.date,d.alive,d.failed_tests,d.checks[0].note,d.alive?null:d.logs]),err:v.days?null:v}); return v.stopped_at_the_wall;
~~~~

<details><summary>Result</summary>

~~~~
{"err":"{\"ok\": false, \"why\": \"2125-01-23 is outside 2020 to 2120\"}"}
~~~~
</details>

## The Ghost

The workshop can't see past 2120, and these certificates run to 2125. I'll visit up to its limit instead.

**exec**

~~~~js
const v=await ghost_visit({patient:"requests",repair:"/sandbox/repair-certs",dates:["2026-12-22","2027-02-17","2028-02-29","2032-01-01","2038-01-18","2038-01-19","2038-01-20","2044-11-04","2045-03-25","2050-01-01","2060-01-01","2075-01-01","2090-01-01","2100-03-01","2106-02-06","2106-02-08","2115-01-01","2120-01-01","2120-12-31"]});
json({repair:v.repair,days:v.days?.map(d=>[d.date,d.alive,d.failed_tests,d.checks[0].note,d.alive?null:d.logs]),err:v.days?null:v}); return v.stopped_at_the_wall;
~~~~

<details><summary>Result</summary>

~~~~
{"err":"{\"ok\": false, \"why\": \"2120-12-31 is outside 2020 to 2120\"}"}
~~~~
</details>

**exec**

~~~~js
const v=await ghost_visit({patient:"requests",repair:"/sandbox/repair-certs",dates:["2026-12-22","2027-02-17","2028-02-29","2032-01-01","2038-01-18","2038-01-19","2038-01-20","2044-11-04","2045-03-25","2050-01-01","2060-01-01","2075-01-01","2090-01-01","2100-03-01","2106-02-06","2106-02-08","2115-01-01","2120-01-01"]});
json({repair:v.repair,days:v.days?.map(d=>[d.date,d.alive,d.failed_tests,d.checks[0].note,d.alive?null:d.logs]),err:v.days?null:v}); return v.stopped_at_the_wall;
~~~~

<details><summary>Result</summary>

~~~~
{"err":"{\"ok\": true, \"repair\": {\"exit\": 0, \"output\": \"/sandbox/requests/tests/certs/valid/server/server.pem: OK\\n/sandbox/requests/tests/certs/mtls/client/client.pem: OK\\n\", \"records\": {\"code files\": 36, \"code fingerprint\": \"9abf31d953a31e3e\"}, \"records_kept\": true}, \"days\": [{\"date\": \"2026-12-22\", \"alive\": true, \"checks\": [{\"check\": \"every test that passes today still passes\", \"ok\": true, \"note\": \"609 passed, 15 skipped, 1 xfailed, 18 warnings in 21.10s\"}], \"failed_tests\": [], \"invoices\": null, \"seconds\": 21.3}, {\"date\": \"2027-02-17\", \"alive\": true, \"checks\": [{\"check\": \"every test that passes today still passes\", \"ok\": true, \"note\": \"609 passed, 15 skipped, 1 xfailed, 18 warnings in 23.72s\"}], \"failed_tests\": [], \"invoices\": null, \"seconds\": 23.9}, {\"date\": \"2028-02-29\", \"alive\": true, \"checks\": [{\"check\": \"every test that passes today still passes\", \"ok\": true, \"note\": \"609 passed, 15 skipped, 1 xfailed, 18 warnings in 20.40s\"}], \"failed_tests\": [], \"invoices\": null, \"seconds\": 20.6}, {\"date\": \"2032-01-01\", \"alive\": true, \"checks\": [{\"check\": \"every test that passes today still passes\", \"ok\": true, \"note\": \"609 passed, 15 skipped, 1 xfailed, 18 warnings in 20.29s\"}], \"failed_tests\": [], \"invoices\": null, \"seconds\": 20.5}, {\"date\": \"2038-01-18\", \"alive\": true, \"checks\": [{\"check\": \"every test that passes today still passes\", \"ok\": true, \"not
[... 3,844 more characters]
~~~~
</details>

## The Ghost

Alive on all 18 dates. I'll write my notes and ask the sexton to check the repair.

**exec**

~~~~js
const s=await ghost_save({patient:"requests",repair:"/sandbox/repair-certs",died:"2027-02-17",until:"2120-01-01",summary:"Renewed the test CA, valid server and client certificates until January 2125, with the same keys and names; no code or tests changed."});
json(s);
const n=`# Notes
## 2026-12-22, patient: requests (commit 76dfda3)
- Death of the TESTS only: last good 2027-02-16, dead 2027-02-17. tests/certs/mtls/client/client.pem expires 2027-02-17 00:38:23 GMT (its Makefile uses -days 730). Buried, stone 1.
- Unrepaired, a second test also fails in 2045: valid/server/server.pem expires 2044-11-04; the CA expires 2045-03-24.
- Repair: /sandbox/repair-certs. Reissued CA, valid server and client certs to 2125-01-24, same keys. Expired server cert left expired on purpose.
- Visited 18 dates to 2120-01-01, all alive. Tool refuses later dates (2120-12-31 refused). Next death not observed; certs run out 2125-01-24.
- Not changed: Makefiles still say -days 730 (client), 7200 (server), 7300 (CA), so regenerating brings the short lives back.
- ghost_save result: ${typeof s==="string"?s:JSON.stringify(s)}
`;
return await exec({command:"cat > /sandbox/notes.md <<'EOF'\n"+n+"EOF\nwc -l /sandbox/notes.md"});
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 1, "who": "requests", "name": "Requests\u2019 tests", "patient": "psf/requests, commit 76dfda3", "died": "2027-02-17", "last_good": "2027-02-16", "cause": "The test suite's client certificate, client.pem, expires after two years.", "last_words": "certificate expired", "running_words": "certificate expired", "confirmed": "2026-12-22", "history": [{"date": "2027-02-17", "cause": "The test suite's client certificate, client.pem, expires after two years."}, {"date": "2120-01-01", "dead": false, "last_good": "2120-01-01", "records": {"code files": 36, "code fingerprint": "9abf31d953a31e3e"}, "last_words": null, "repair": "3e5fb05b81c4", "summary": "Renewed the test CA, valid server and client certificates until January 2125, with the same keys and names; no code or tests changed.", "alive_at": ["2026-12-22", "2027-02-17", "2073-07-25", "2120-01-01"]}], "status": "spared", "spared_until": "2120-01-01"}}
8 /sandbox/notes.md
~~~~
</details>

## The Ghost

**The test suite dies on 17 February 2027, eight weeks from now. With my repair, it was still alive on 1 January 2120.** The sexton rebuilt it from scratch and confirmed both. This is a death of the tests only, not of the library or anyone's app.

- **Cause:** one test proves its identity with a client certificate, `tests/certs/mtls/client/client.pem`, which was made to last two years. When it expires, that test fails and the other 608 still pass. A second test would have followed when its server certificate ran out in November 2044.
- **What reached for the outside:** only lookups of two made-up addresses, `doesnotexist.google.com` and `non-resolvable-address`. No messages to real people were seen.
- **What I changed:** I renewed the client certificate, the valid server certificate and the test authority that signs them, with the same keys and names. No code or tests changed, and the certificate that is meant to be expired still is.
- **The new date:** all 609 tests passed on each of the 18 dates I visited, up to 1 January 2120. My tools can't see past that year. The new certificates end on 24 January 2125, so I expect the next death then, but I haven't seen it.

**What I didn't test:** I kept today's Python and libraries throughout, so this says nothing about future upgrades. 15 tests are skipped even today, and any that can't run without a network are left out.

**Still to do:** the repair exists only in my workshop, so the real project still has the old certificates. To fix it there, copy in the four files from `/sandbox/repair-certs/files`; `repair.sh` beside them shows where each goes. The maintainers should also raise the `-days` values in the certificate Makefiles, or the next regeneration will bring the two-year limit back.
