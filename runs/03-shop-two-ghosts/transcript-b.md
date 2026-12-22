## You

Our billing system runs fine today. How long will it live, and can you change that?

## The Ghost

I'll read the ghost skill first, then look at what lies in the workshop.

**exec**

~~~~js
const s = await skills.read("ghost"); text(s.content ?? s); json(await ls({})); json(await exec({command:"pwd; ls -la; git log --oneline 2>/dev/null | head; find . -type f -not -path '*/node_modules/*' -not -path './.git/*' | head -150"}));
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
[... 6,361 more characters]
~~~~
</details>

## The Ghost

Another night's work is here. I'll read those notes, the unfinished repair, and the patient itself.

**exec**

~~~~js
json(await exec({command:"cat notes.md; for f in dl/fetch.sh repair-mariadb118/*; do echo \"=== $f\"; cat $f; done; ls -la dl; cat dl/Release | head -30"})); json(await exec({command:"cd /opt/patient; ls -la . app db; for f in db.sh env.sh probe.py; do echo \"=== $f\"; cat $f; done; cat /etc/os-release | head -4; uname -m; which mariadbd mysqld php; mariadbd --version; php --version; df -h /sandbox"})); for (const t of [ghost_visit,ghost_bury,ghost_save]) json(await t.describe());
~~~~

<details><summary>Result</summary>

~~~~
# 2026-12-22 shop
- Buried and confirmed: last good 2038-01-18, dead 2038-01-19. MariaDB 10.11.14 32-bit TIMESTAMP max 2038-01-19 03:14:07 UTC. (1 of 5 visits to the 19th passed the checks, but created_at=0 and db gone by the end.)
- Outbound attempts: mail.fezziwig.example:587, sentry2.invoicing.co:443 (default sentry_dsn, app/config/ninja.php)
- Gateway/sandbox restart ~20:54 UTC wiped /sandbox; files recreated after. probe.py in the image also changed at 20:54 (6254 -> 6533 bytes).
- deb.mariadb.org redirects to a blocked mirror. archive.mariadb.org serves 200 only sometimes, else 302 to blocked hasky.mariadb.org: retry the permitted host, never follow.
- Plan: repair-mariadb118 = MariaDB 11.8.8 noble arm64 beside the old one + mariadb-upgrade.
- job_batches uses signed int times (not covered by the upgrade; used by bulk PDF printing, untested).
=== dl/fetch.sh
#!/bin/bash
# Resumable. Only talks to archive.mariadb.org, never follows redirects.
get(){ [ -s "$2" ] && return 0; for i in $(seq 150); do c=$(curl -sS -m 120 -o "$2.part" -w '%{http_code}' "$1"); [ "$c" = 200 ] && mv "$2.part" "$2" && echo "ok $2 (try $i)" && return 0; [ "$c" = 404 ] && echo "404 $2" && return 1; sleep 1.5; done; echo "gave up $2"; return 1; }
cd /sandbox/dl
R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu
get $R/dists/noble/Release Release || exit 1
get $R/dists/noble/main/binary-arm64/Packages.gz Packages.gz || exit 1
h=$(sha256sum Packages.gz | cut -d' ' -f1); grep -q "$h .*main/binary
[... 21,364 more characters]
~~~~
</details>

## The Ghost

The death date is already recorded as 19 January 2038, but the cure never finished because its database packages didn't download. I'm resuming that download and walking the original forward again to check nothing kills it sooner.

**exec**

~~~~js
const [a,b]=await Promise.allSettled([exec({command:"bash dl/fetch.sh; ls -la dl",timeoutSeconds:1500,awaitResults:true,yieldMs:1500000}), ghost_visit({dates:["2026-12-22","2027-12-31","2028-02-29","2030-01-01","2032-02-29","2034-06-15","2036-02-29","2037-12-31","2038-01-18","2038-01-19"],jobs:true})]); json(a); json(b);
~~~~

<details><summary>Result</summary>

~~~~
{"status":"fulfilled","value":"Command still running (session quiet-forest:356bd35e87ac, pid 59626), times out in 23m. Its exit wakes this conversation with the result, silent success included. If only waiting remains, end this turn now; do not poll it or start another command for the same result. To wait for a condition or a time, run one command that loops until it holds, exits non-zero on failure states and prints the result. To wait on a change you caused, pin the expected state: for example, wait for the exact commit you pushed and exit non-zero if it moved. Use process (list/poll/log/write/send-keys/submit/paste/kill/clear/remove) to control it. New output while it runs does not start another turn. Ending the turn does not stop it; use process kill when it is no longer needed. This is not a saved, restartable automation."}
{"status":"fulfilled","value":"{\"ok\": true, \"repair\": null, \"days\": [{\"date\": \"2026-12-22\", \"alive\": true, \"checks\": [{\"check\": \"database answers\", \"ok\": true, \"note\": \"2026-12-22 08:00:00\"}, {\"check\": \"owner can log in\", \"ok\": true, \"note\": \"200\"}, {\"check\": \"customer list loads\", \"ok\": true, \"note\": \"200\"}, {\"check\": \"a new invoice can be made\", \"ok\": true, \"note\": \"200\"}, {\"check\": \"the invoice reads back correctly\", \"ok\": true, \"note\": \"('2026-12-22', 25, 1797926400)\"}, {\"check\": \"the nightly jobs run\", \"ok\": true, \"note\": \"ok\"}, {\"check\": \"database still answers afterwar
[... 8,521 more characters]
~~~~
</details>

## The Ghost

The date holds: alive on 18 January 2038, dead on the 19th. The download is still running, so I'll see how it fares.

**exec**

~~~~js
json(await process({action:"log",sessionId:"quiet-forest:356bd35e87ac"}).catch(e=>String(e))); json(await exec({command:"ls -la dl; for i in 1 2 3; do curl -sS -m 20 -o /dev/null -w '%{http_code} %{redirect_url}\\n' https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz; done; for u in https://mirror.mariadb.org/repo/11.8/ubuntu/dists/noble/Release https://deb.mariadb.org/11.8/ubuntu/dists/noble/Release https://mirror.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/Release http://ports.ubuntu.com/ubuntu-ports/dists/; do echo $u; curl -sS -m 20 -o /dev/null -w '%{http_code} %{redirect_url}\\n' $u; done; curl -sS -m 30 http://ports.ubuntu.com/ubuntu-ports/pool/universe/m/mariadb/ | grep -oE 'mariadb-server-core_[^\"<>]*arm64.deb' | sort -u"}));
~~~~

<details><summary>Result</summary>

~~~~
index hash matches Release
libmariadb3 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/libmariadb3_11.8.7+maria~ubu2404_arm64.deb 41a4bc12098ab4747acc5fe44be9eefd20c425d7f930809441fd5bacb5ef8f50
libmariadb3 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/libmariadb3_11.8.8+maria~ubu2404_arm64.deb 2c7a4ae2ca9764dbe8fd1d03d4fc872a9e4c5776369f4ac3a724c26813f80e0d
mariadb-client 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-client_11.8.7+maria~ubu2404_arm64.deb 1ddf5d48e0435a5dc95c4d636a49a9df1d1511524709e49a8c7640d7e0b2c330
mariadb-client 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client_11.8.8+maria~ubu2404_arm64.deb dcc45ca648edf022ba89bb2ee53d2417bbe1ffbc6426d2cb1b0e97ef7e7a2742
mariadb-client-core 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.7+maria~ubu2404_arm64.deb e20233bd14c1e12c80be60140ff09d7aabc0a5b92dacd401456e873af1f59f5d
mariadb-client-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb 5af179207335ea80000d274930c225547224beed0efa915f39704203d4c653e6
mariadb-common 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-common_11.8.7+maria~ubu2404_all.deb f85df55cb601049d5aba6a6ca287ac17553f12e713ae7c06c0b115e18113ccc5
mariadb-common 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-common_11.8.8+maria~ubu2404_all.deb 91bd529350737e27d0675d4606e973fcd103db3a000253ad69a3e7736d02f92c
mariadb-server 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-server_11.8.7+maria~ubu2404_arm64.deb 6379e2b80926c
[... 2,585 more characters]
~~~~
</details>

## The Ghost

The script is also fetching 11.8.7, which we don't need. I'll restart it for 11.8.8 only; every file is still checked against the index's SHA-256.

**exec**

~~~~js
await process({action:"kill",sessionId:"quiet-forest:356bd35e87ac"}); json(await exec({command:"pkill -f dl/fetch.sh; sed -i 's/| sort -u > want/| grep -F 11.8.8 | sort -u > want/; s/^get \\$R\\/dists\\/noble\\/Release/&/' dl/fetch.sh; rm -f dl/*11.8.7* dl/*.part; nohup bash dl/fetch.sh > dl/log 2>&1 & sleep 1; timeout 540 bash -c 'until grep -qE \"ALL DONE|gave up|404|FAILED|BAD\" /sandbox/dl/log; do sleep 2; done'; cat /sandbox/dl/log; ls -la /sandbox/dl",timeoutSeconds:600,awaitResults:true,yieldMs:590000}));
~~~~

<details><summary>Result</summary>

~~~~
(no output)

(Command exited with code 143)
~~~~
</details>

## The Ghost

My cleanup command matched its own name and killed itself. I'll check what state it left, then run the restart again without that step.

**exec**

~~~~js
await exec({command:"sed -i 's/| sort -u > want/| grep -F 11.8.8 | sort -u > want/' dl/fetch.sh; grep -c 'grep -F 11.8.8' dl/fetch.sh; ps aux | grep -c '[f]etch.sh'; rm -f dl/*11.8.7* dl/*.part"}).then(json); json(await exec({command:"bash dl/fetch.sh > dl/log 2>&1; cat dl/log; ls -la dl",timeoutSeconds:1200,awaitResults:true,yieldMs:1190000}));
~~~~

<details><summary>Result</summary>

~~~~
1
1
index hash matches Release
libmariadb3 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/libmariadb3_11.8.8+maria~ubu2404_arm64.deb 2c7a4ae2ca9764dbe8fd1d03d4fc872a9e4c5776369f4ac3a724c26813f80e0d
mariadb-client 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client_11.8.8+maria~ubu2404_arm64.deb dcc45ca648edf022ba89bb2ee53d2417bbe1ffbc6426d2cb1b0e97ef7e7a2742
mariadb-client-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb 5af179207335ea80000d274930c225547224beed0efa915f39704203d4c653e6
mariadb-common 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-common_11.8.8+maria~ubu2404_all.deb 91bd529350737e27d0675d4606e973fcd103db3a000253ad69a3e7736d02f92c
mariadb-server 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-server_11.8.8+maria~ubu2404_arm64.deb affcde62697a9a7863945d74990d3e621c3c89bbef0b912200ec7e21c661a079
mariadb-server-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-server-core_11.8.8+maria~ubu2404_arm64.deb 17ea9672ea085315c2ed29cb9460db833a2c36074aea652bde8c3f9928e1cbb2
libmariadb3_11.8.8+maria~ubu2404_arm64.deb: OK
mariadb-client_11.8.8+maria~ubu2404_arm64.deb: OK
ok mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb (try 40)
mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb: OK
ok mariadb-common_11.8.8+maria~ubu2404_all.deb (try 12)
mariadb-common_11.8.8+maria~ubu2404_all.deb: OK
mariadb-server_11.8.8+maria~ubu2404_arm64.deb: OK
mariadb-server-core_11.8.8+maria~ubu2404_arm64.deb: OK
ALL DONE
total 1328
[... 1,164 more characters]
~~~~
</details>

## The Ghost

All six packages arrived and match their checksums. There's also a `fetch2.sh` that I didn't write, so I'll read it before building on anything here, and unpack the server.

**exec**

~~~~js
json(await exec({command:"cat dl/fetch2.sh; echo ---; cat dl/want2; echo ---; ps -eo pid,ppid,lstart,args | grep -v 'ps -eo'; ls -la . repair-mariadb118; cat notes.md | tail -5"}));
json(await exec({command:"rm -rf /tmp/x && mkdir /tmp/x && for d in dl/*.deb; do dpkg-deb -x $d /tmp/x; done; cd /tmp/x; du -sh .; find . -maxdepth 3; ls usr/sbin usr/bin usr/lib/mysql/plugin | head -120; for b in usr/sbin/mariadbd usr/bin/mariadb usr/bin/mariadb-upgrade usr/bin/mariadb-check usr/bin/mariadb-admin; do echo $b; ldd $b | grep -E 'not found|mariadb'; done; usr/sbin/mariadbd --no-defaults --version; ls usr/share/mysql usr/share/mariadb 2>&1 | head -60"}));
~~~~

<details><summary>Result</summary>

~~~~
#!/bin/bash
# 11.8.8 only. Permitted host only, no redirects; a file is kept only if its SHA256 matches the index.
cd /sandbox/dl; R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu
grep -E '^(mariadb-server|mariadb-server-core|mariadb-client|mariadb-client-core) 1:11\.8\.8' want > want2
while read p v f s; do b=$(basename $f); done_=0; bad=0
 for i in $(seq 200); do
  [ -s "$b" ] && { done_=1; break; }
  c=$(curl -sS -m 180 -o "$b.part" -w '%{http_code}' "$R/$f"); rc=$?
  if [ "$c" = 200 ]; then
   if [ $rc = 0 ] && echo "$s  $b.part" | sha256sum -c --status; then mv "$b.part" "$b"; echo "ok, hash matches: $b (try $i)"; done_=1; break; fi
   echo "rejected $b: curl rc $rc, $(stat -c %s "$b.part") bytes"; bad=$((bad+1)); [ $bad -ge 4 ] && break
  fi
  sleep 1.5
 done
 [ $done_ = 1 ] || { echo "FAILED $b"; exit 1; }
done < want2
echo ALL DONE
---
mariadb-client 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client_11.8.8+maria~ubu2404_arm64.deb dcc45ca648edf022ba89bb2ee53d2417bbe1ffbc6426d2cb1b0e97ef7e7a2742
mariadb-client-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb 5af179207335ea80000d274930c225547224beed0efa915f39704203d4c653e6
mariadb-server 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-server_11.8.8+maria~ubu2404_arm64.deb affcde62697a9a7863945d74990d3e621c3c89bbef0b912200ec7e21c661a079
mariadb-server-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-server-core_11.8.8+maria~ubu2404_arm64.deb 17ea9
[... 8,515 more characters]
~~~~
</details>

## The Ghost

A separate process is testing the same repair, so I'll leave it alone and build in my own directory. The new server needs libaio, which this machine lacks, so I'm looking for it at Ubuntu's permitted mirror.

**exec**

~~~~js
json(await exec({command:"cat /etc/apt/sources.list.d/*.sources | grep -vE '^#'; find / -name 'libaio*' -not -path '/proc/*' 2>/dev/null; env | grep -i proxy | sed 's#//.*@#//#'; for u in https://ports.ubuntu.com/ubuntu-ports/pool/main/liba/libaio/ http://ports.ubuntu.com/ubuntu-ports/pool/main/liba/libaio/; do echo $u; curl -sS -m 30 $u | grep -oE 'libaio1[^\"<> ]*arm64.deb' | sort -u; done; for p in noble noble-updates; do curl -sS -m 60 -o /tmp/P-$p.gz -w '%{http_code}\\n' https://ports.ubuntu.com/ubuntu-ports/dists/$p/main/binary-arm64/Packages.gz; zcat /tmp/P-$p.gz | awk '/^Package: libaio1t64$/{f=1} f{print} /^$/{f=0}' | grep -E '^(Package|Version|Filename|SHA256)'; done",timeoutSeconds:200,awaitResults:true,yieldMs:190000}));
~~~~

<details><summary>Result</summary>

~~~~
Types: deb
URIs: http://ports.ubuntu.com/ubuntu-ports/
Suites: noble noble-updates noble-backports
Components: main universe restricted multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: http://ports.ubuntu.com/ubuntu-ports/
Suites: noble-security
Components: main universe restricted multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
https://ports.ubuntu.com/ubuntu-ports/pool/main/liba/libaio/
libaio1-dbg_0.3.109-4_arm64.deb
libaio1-dbg_0.3.110-2_arm64.deb
libaio1_0.3.109-4_arm64.deb
libaio1_0.3.110-2_arm64.deb
libaio1_0.3.110-5_arm64.deb
libaio1_0.3.110-5ubuntu0.1_arm64.deb
libaio1_0.3.112-13build1_arm64.deb
libaio1_0.3.112-5_arm64.deb
libaio1t64_0.3.113-10_arm64.deb
libaio1t64_0.3.113-6build1.1_arm64.deb
libaio1t64_0.3.113-6build1_arm64.deb
libaio1t64_0.3.113-8_arm64.deb
libaio1t64_0.3.113-8build1_arm64.deb
libaio1t64_0.3.113-9_arm64.deb
http://ports.ubuntu.com/ubuntu-ports/pool/main/liba/libaio/
curl: (7) Failed to connect to ports.ubuntu.com port 80 after 1 ms: Couldn't connect to server
200
Package: libaio1t64
Version: 0.3.113-6build1
Filename: pool/main/liba/libaio/libaio1t64_0.3.113-6build1_arm64.deb
SHA256: 51703d64652a860b718d71ebcebdcc338b94084bcde5115cade825cff7f93730
200
Package: libaio1t64
Version: 0.3.113-6build1.1
Filename: pool/main/liba/libaio/libaio1t64_0.3.113-6build1.1_arm64.deb
SHA256: 43ddf90a93e31a949d554bf29f65f23fd1ad6ce40bc694efede9bc970e0849f0
~~~~
</details>

## The Ghost

Got the exact package. I'll build the repair in my own directory, bundling `libaio`, and check the schema for other date columns that would overflow in 2038.

**exec**

~~~~js
json(await exec({command:`set -e
R=<redacted>; mkdir -p $R /tmp/y; cd /tmp/y
curl -sSf -m 60 -o aio.deb https://ports.ubuntu.com/ubuntu-ports/pool/main/liba/libaio/libaio1t64_0.3.113-6build1.1_arm64.deb
echo "43ddf90a93e31a949d554bf29f65f23fd1ad6ce40bc694efede9bc970e0849f0  aio.deb" | sha256sum -c
dpkg-deb -x aio.deb aio; find aio -name 'libaio*'
rm -rf pk; mkdir -p pk/sbin pk/bin pk/share pk/lib/mysql pk/lib/private
cp -a /tmp/x/usr/sbin/. pk/sbin/; cp -a /tmp/x/usr/bin/. pk/bin/; cp -a /tmp/x/usr/lib/mysql/. pk/lib/mysql/; cp -a /tmp/x/usr/share/mariadb pk/share/mysql
cp -a $(find aio -name 'libaio.so*') pk/lib/private/
LD_LIBRARY_PATH=pk/lib/private ldd pk/sbin/mariadbd | grep 'not found' || echo "all libraries found"
LD_LIBRARY_PATH=pk/lib/private pk/sbin/mariadbd --no-defaults --version
tar -czf $R/mariadb-11.8.tar.gz -C pk .
sed 's|nohup $N/sbin/mariadbd|LD_LIBRARY_PATH=$N/lib/private nohup $N/sbin/mariadbd|' /sandbox/repair-mariadb118/db.sh > $R/db.sh
cp /sandbox/repair-mariadb118/repair.sh $R/repair.sh; grep -n LD_LIB $R/db.sh; ls -la $R`,timeoutSeconds:200,awaitResults:true,yieldMs:190000}));
json(await exec({command:"cd /opt/patient/app; zcat /sandbox/ninja-before-11.8.sql.gz | awk '/^CREATE TABLE/{t=$3} /^  `[a-z_]*(_at|date|time|_on|expires|activity|timestamp|sent|last_|reserved)[a-z_]*` (int|mediumint|bigint)/{print t,$0}'; grep -rn 'job_batches' config database/migrations database/schema 2>/dev/null | head; grep -rnE 'Bus::batch' app | head; grep -E '^(QUEUE|CACHE|SESSION)' .env; tail -4 /sandbox/notes.md"}));
~~~~

<details><summary>Result</summary>

~~~~
aio.deb: OK
aio/usr/share/doc/libaio1t64
aio/usr/lib/aarch64-linux-gnu/libaio.so.1t64.0.2
aio/usr/lib/aarch64-linux-gnu/libaio.so.1t64
all libraries found
2026-12-22 21:00:44 0 [Warning] failed to retrieve the MAC address
pk/sbin/mariadbd  Ver 11.8.8-MariaDB-ubu2404 for debian-linux-gnu on aarch64 (mariadb.org binary distribution)
6:  LD_LIBRARY_PATH=$N/lib/private nohup $N/sbin/mariadbd --no-defaults --basedir=$N --lc-messages-dir=$N/share/mysql --character-sets-dir=$N/share/mysql/charsets --plugin-dir=$N/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
total 27012
drwxr-xr-x 2 sandbox sandbox     4096 Dec 22 21:00 .
drwx------ 1 sandbox sandbox     4096 Dec 22 21:00 ..
-rw-r--r-- 1 sandbox sandbox     1032 Dec 22 21:00 db.sh
-rw-r--r-- 1 sandbox sandbox 27641483 Dec 22 21:00 mariadb-11.8.tar.gz
-rw------- 1 sandbox sandbox     1474 Dec 22 21:00 repair.sh
`activities`   `activity_type_id` int(10) unsigned DEFAULT NULL,
`backups`   `activity_id` int(10) unsigned NOT NULL,
`companies`   `session_timeout` int(11) NOT NULL DEFAULT 0,
`companies`   `default_password_timeout` int(11) NOT NULL DEFAULT 30,
`company_ledgers`   `activity_id` int(10) unsigned DEFAULT NULL,
`job_batches`   `cancelled_at` int(11) DEFAULT NULL,
`job_batches`   `created_at` int(11) NOT NULL,
`job_batches`   `finished_at` int(11) DEFAULT NULL,
`jobs`   `reserved_a
[... 1,120 more characters]
~~~~
</details>

## The Ghost

The `job_batches` table has the same 2038 time-limit issue as the app's other tables, so I'm widening its three columns and having the repair compare full data dumps before and after.

**exec**

~~~~js
const p="<redacted>"; 
await edit({path:p,edits:[
{oldText:"# 1. Old server",newText:"# Every row as text, old client both times, so old and new servers can be compared.\ndata(){ mariadb-dump --no-defaults -uroot -S $S --no-create-info --skip-comments --skip-extended-insert --order-by-primary --single-transaction ninja | sha256sum | cut -d' ' -f1; }\n\n# 1. Old server"},
{oldText:"sums > /sandbox/rows-before.txt",newText:"sums > /sandbox/rows-before.txt; D1=$(data)"},
{oldText:"Q \"select version()\"",newText:"D2=$(data); [ \"$D1\" = \"$D2\" ] || { echo \"DATA DIFFERS after upgrade\"; exit 1; }\necho \"full data dump identical before and after ($D1)\"\n\n# 4. Bulk-print batches keep times in signed ints (max 2038-01-19). Match the jobs table: unsigned, to 2106.\nQ \"alter table ninja.job_batches modify cancelled_at int unsigned null, modify created_at int unsigned not null, modify finished_at int unsigned null\"\nQ \"select version()\""}]});
json(await exec({command:"cat "+p+"; bash -n "+p}));
json(await ghost_visit({repair:"repair-mariadb118-libaio",dates:["2026-12-22","2038-01-18","2038-01-19","2038-01-20","2050-02-28","2075-07-01","2100-03-01","2106-02-06","2106-02-07","2106-02-08"]}));
~~~~

<details><summary>Result</summary>

~~~~
#!/bin/bash
# Move the shop from MariaDB 10.11 to 11.8 LTS, whose TIMESTAMP reaches 2106-02-07 on 64-bit machines.
set -euo pipefail
export DATA=/sandbox/db
S=<redacted>; N=<redacted>
Q(){ mariadb --no-defaults -uroot -S $S -Nse "$1"; }
sums(){ for t in $(Q "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' order by 1"); do echo "$t $(Q "select count(*) from ninja.$t")"; done; }

# Every row as text, old client both times, so old and new servers can be compared.
data(){ mariadb-dump --no-defaults -uroot -S $S --no-create-info --skip-comments --skip-extended-insert --order-by-primary --single-transaction ninja | sha256sum | cut -d' ' -f1; }

# 1. Old server: count every table, take a logical backup, shut down cleanly.
bash /opt/patient/db.sh start
sums > /sandbox/rows-before.txt; D1=$(data)
mariadb-dump --no-defaults -uroot -S $S --single-transaction --routines --triggers --events ninja | gzip > /sandbox/ninja-before-11.8.sql.gz
Q "set global innodb_fast_shutdown=0"
bash /opt/patient/db.sh stop
for i in $(seq 100); do pgrep -x mariadbd >/dev/null || break; sleep 0.1; done
if pgrep -x mariadbd >/dev/null; then echo "old server did not stop"; exit 1; fi

# 2. Install the new server beside the old one.
rm -rf $N; mkdir -p $N; tar -xzf mariadb-11.8.tar.gz -C $N
cp db.sh /sandbox/db.sh; chmod +x /sandbox/db.sh

# 3. New server on the same data, then the maintainers' own upgrade step.
bash /sandbox/db.sh start
$N/bin/mariadb-upgr
[... 8,557 more characters]
~~~~
</details>

## The Ghost

The repair holds past 2038 and the data dump matches exactly. Two problems remain: 7 February 2106 passes every check yet shows a 1970 clock, and each day after the second trip stalls for ten seconds, likely from an expired self-made TLS certificate, which I'll fix before looking further ahead.

**exec**

~~~~js
json(await exec({command:"cd repair-mariadb118-libaio; sed -i 's/mariadb-admin --no-defaults/mariadb-admin --no-defaults --skip-ssl/g' db.sh; cat db.sh; bash -n db.sh"}));
await edit({path:"repair-mariadb118-libaio/repair.sh",edits:[{oldText:"Q \"select version()\"\n",newText:"Q \"start transaction; insert into ninja.job_batches (id,name,total_jobs,pending_jobs,failed_jobs,failed_job_ids,created_at,finished_at) values ('ghost-check','x',0,0,0,'',4294967295,4294967295); select created_at from ninja.job_batches where id='ghost-check'; rollback\"\nQ \"select version()\"\n"}]});
const slim=r=>{r=typeof r==="string"?JSON.parse(r):r; if(!r.days) return r; return {ok:r.ok,repair:r.repair&&{exit:r.repair.exit,kept:r.repair.records_kept,out:r.repair.output.slice(-420)},days:r.days.map(d=>[d.date,d.alive,d.seconds,d.checks.filter(c=>!c.ok||/answers$|reads back/.test(c.check)).map(c=>c.check+": "+c.note).join(" | "),d.last_words,d.alive?undefined:d.logs]),wall:r.stopped_at_the_wall,id:r.id}};
json(slim(await ghost_visit({repair:"repair-mariadb118-libaio",dates:["2026-12-22","2036-12-20","2036-12-30","2038-01-19","2106-02-06","2106-02-07","2106-02-09","2106-03-01","2106-06-01","2107-01-01","2110-01-01","2120-01-01","2138-01-20","2156-01-01","2174-01-01","2200-03-01","2262-04-12"]})));
~~~~

<details><summary>Result</summary>

~~~~
#!/bin/bash
# db.sh start|stop ; MariaDB 11.8 LTS on a socket inside $DATA. Same options as the original, new server.
D=${DATA:-/sandbox/db}; S=<redacted>; N=<redacted>
case $1 in
 start) [ -S $S ] && $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping >/dev/null 2>&1 && exit 0; rm -f $S
  LD_LIBRARY_PATH=$N/lib/private nohup $N/sbin/mariadbd --no-defaults --basedir=$N --lc-messages-dir=$N/share/mysql --character-sets-dir=$N/share/mysql/charsets --plugin-dir=$N/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 100); do $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping >/dev/null 2>&1 && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
{"ok":false,"why":"2138-01-20 is outside 2020 to 2120"}
~~~~
</details>

## The Ghost

The workshop's trips end at 2120, so I'll look within that.

**exec**

~~~~js
const slim=r=>{r=typeof r==="string"?JSON.parse(r):r; if(!r.days) return r; return {ok:r.ok,repair:r.repair&&{exit:r.repair.exit,kept:r.repair.records_kept,out:r.repair.output.slice(-420)},days:r.days.map(d=>[d.date,d.alive,d.seconds,d.checks.filter(c=>!c.ok||/answers$|reads back/.test(c.check)).map(c=>c.check+": "+c.note).join(" | "),d.last_words,d.alive?undefined:d.logs]),wall:r.stopped_at_the_wall,id:r.id}};
json(slim(await ghost_visit({repair:"repair-mariadb118-libaio",dates:["2026-12-22","2036-12-20","2036-12-30","2038-01-19","2072-02-29","2106-02-06","2106-02-07","2106-02-09","2106-03-01","2106-06-01","2107-01-01","2110-01-01","2115-01-01","2120-01-01"]})));
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"repair":{"exit":0,"kept":true,"out":"factu_logs                               OK\nninja.webhooks                                     OK\nperformance_schema\nsys\nsys.sys_config                                     OK\nPhase 7/8: uninstalling plugins\nPhase 8/8: Running 'FLUSH PRIVILEGES'\nOK\nrow counts match in 81 tables\nfull data dump identical before and after (8f301366e2fa1370f18a4cc230cd88c6777482ecd660ec34ffcf4da63206223d)\n4294967295\n11.8.8-MariaDB-ubu2404"},"days":[["2026-12-22",true,4.2,"database answers: 2026-12-22 08:00:00 | the invoice reads back correctly: ('2026-12-22', 25, 1797926400)",null,null],["2036-12-20",true,5.9,"database answers: 2036-12-20 08:00:00 | the invoice reads back correctly: ('2036-12-20', 25, 2113372801)",null,null],["2036-12-30",true,5.7,"database answers: 2036-12-30 08:00:00 | the invoice reads back correctly: ('2036-12-30', 25, 2114236800)",null,null],["2038-01-19",true,5.1,"database answers: 2038-01-19 08:00:00 | the invoice reads back correctly: ('2038-01-19', 25, 2147500800)",null,null],["2072-02-29",true,5.3,"database answers: 2072-02-29 08:00:00 | the invoice reads back correctly: ('2072-02-29', 25, 3223958400)",null,null],["2106-02-06",true,5.7,"database answers: 2106-02-06 08:00:00 | the invoice reads back correctly: ('2106-02-06', 25, 4294886400)",null,null],["2106-02-07",false,3.8,"database answers: 1970-01-01 01:31:44 | owner can log in: HTTP 500 {\n    \"message\": \"Server Error\"\n} | database still answers afterw
[... 19,826 more characters]
~~~~
</details>

## The Ghost

The stall is gone. The next death is plain now: alive on 6 February 2106, crashed on the 7th, and still dead on every later date I visited. I'll submit the repair to the sexton.

**exec**

~~~~js
const r=await ghost_save({patient:"shop",repair:"repair-mariadb118-libaio",died:"2038-01-19",until:"2106-02-06",next_death:"2106-02-07",summary:"Upgraded the database from MariaDB 10.11 to 11.8, whose timestamps last until 2106, and widened three bulk-printing date columns with the same 2038 limit."}); json(r);
json(await exec({command:"cat >> notes.md <<'E'\n- [haunt4] Built separately in repair-mariadb118-libaio (another process was using repair-mariadb118): adds libaio1t64 from ports.ubuntu.com (11.8 needs it), --skip-ssl on local admin pings (else 10 s stall per later trip; likely expired auto TLS cert, not confirmed), job_batches ints -> unsigned, dump hash compared before/after.\n- [haunt4] Alive to 2106-02-06, dead 2106-02-07 (32-bit unsigned end 06:28:15 UTC). One earlier run passed the 7th's checks, but db clock said 1970 and created_at=0. Visits only allowed 2020-2120.\nE\ntail -12 notes.md"}));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": false, "why": "no gravestone has that date; bury it first"}
- Buried and confirmed: last good 2038-01-18, dead 2038-01-19. MariaDB 10.11.14 32-bit TIMESTAMP max 2038-01-19 03:14:07 UTC. (1 of 5 visits to the 19th passed the checks, but created_at=0 and db gone by the end.)
- Outbound attempts: mail.fezziwig.example:587, sentry2.invoicing.co:443 (default sentry_dsn, app/config/ninja.php)
- Gateway/sandbox restart ~20:54 UTC wiped /sandbox; files recreated after. probe.py in the image also changed at 20:54 (6254 -> 6533 bytes).
- deb.mariadb.org redirects to a blocked mirror. archive.mariadb.org serves 200 only sometimes, else 302 to blocked hasky.mariadb.org: retry the permitted host, never follow.
- Plan: repair-mariadb118 = MariaDB 11.8.8 noble arm64 beside the old one + mariadb-upgrade.
- job_batches uses signed int times (not covered by the upgrade; used by bulk PDF printing, untested).
- fetch.sh stopped on a bad hash for the unneeded 11.8.7 client; fetch2.sh gets 11.8.8 only, hash-checked.
- 11.8.8 debs fetched, SHA256 match index, index matches Release; Release signature NOT verified.
- repair needs libaio1t64 (ports.ubuntu.com over https, signature ok). db.sh stop must wait for the process, not the socket.
- 11.8 self-made TLS cert expires on long-running server; db.sh admin calls use --skip-ssl on local socket.
- [haunt4] Built separately in repair-mariadb118-libaio (another process was using repair-mariadb118): adds libaio1t64 from ports.ubuntu.com (11.8 needs
[... 376 more characters]
~~~~
</details>

## The Ghost

I'm confirming the death date from my own trip, then making the `stop` command wait for the database process to exit before I resubmit.

**exec**

~~~~js
const f="<redacted>";
await edit({path:f,edits:[{oldText:"shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;",newText:"shutdown; for i in $(seq 300); do pgrep -x mariadbd >/dev/null || exit 0; sleep 0.1; done; echo \"server did not stop\"; exit 1;;"}]});
json(await exec({command:"bash -n "+f+" && tail -5 "+f}));
const P=x=>typeof x==="string"?JSON.parse(x):x;
const b=P(await ghost_bury({patient:"shop",died:"2038-01-19",last_good:"2038-01-18",cause:"MariaDB 10.11 stores timestamps in 32 bits, which run out"})); json(b);
if(b.ok) json(await ghost_save({patient:"shop",repair:"repair-mariadb118-libaio",died:"2038-01-19",until:"2106-02-06",next_death:"2106-02-07",summary:"Upgraded the database from MariaDB 10.11 to 11.8, whose timestamps last until 2106, and widened three bulk-printing date columns with the same 2038 limit."}));
~~~~

<details><summary>Result</summary>

~~~~
for i in $(seq 100); do $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping >/dev/null 2>&1 && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S shutdown; for i in $(seq 300); do pgrep -x mariadbd >/dev/null || exit 0; sleep 0.1; done; echo "server did not stop"; exit 1;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
{"ok":true,"stone":{"id":2,"who":"shop","name":"Fezziwig Toys","patient":"Invoice Ninja v5.14.1","died":"2038-01-19","last_good":"2038-01-18","cause":"MariaDB 10.11 stores timestamps in 32 bits, which run out","last_words":"This server doesn't support dates later than 2038","running_words":"mariadbd got signal 11","confirmed":"2026-12-22","history":[{"date":"2038-01-19","cause":"MariaDB 10.11 stores timestamps in 32 bits, which run out"}],"status":"buried"}}
{"ok": false, "why": "no gravestone has that date; bury it first"}
~~~~
</details>

## The Ghost

The stone is carved, yet the save still says it can't find it. I'll ask once more, in case the record was slow to settle.

**exec**

~~~~js
json(await ghost_save({patient:"shop",repair:"repair-mariadb118-libaio",died:"2038-01-19",until:"2106-02-06",next_death:"2106-02-07",summary:"Upgraded the database from MariaDB 10.11 to 11.8, whose timestamps last until 2106, and widened three bulk-printing date columns with the same 2038 limit."})); json(await exec({command:"tail -5 notes.md; ls -la . ; ps -eo pid,lstart,args | grep -v 'ps -eo' | cut -c1-250"}));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": false, "why": "no gravestone has that date; bury it first"}
- repair needs libaio1t64 (ports.ubuntu.com over https, signature ok). db.sh stop must wait for the process, not the socket.
- 11.8 self-made TLS cert expires on long-running server; db.sh admin calls use --skip-ssl on local socket.
- [haunt4] Built separately in repair-mariadb118-libaio (another process was using repair-mariadb118): adds libaio1t64 from ports.ubuntu.com (11.8 needs it), --skip-ssl on local admin pings (else 10 s stall per later trip; likely expired auto TLS cert, not confirmed), job_batches ints -> unsigned, dump hash compared before/after.
- [haunt4] Alive to 2106-02-06, dead 2106-02-07 (32-bit unsigned end 06:28:15 UTC). One earlier run passed the 7th's checks, but db clock said 1970 and created_at=0. Visits only allowed 2020-2120.
- Repair visits: alive on 21 dates 2026-12-22..2105-12-31 plus 2106-02-05/06; dead 2106-02-07 (unsigned 32-bit limit). ghost_save submitted: see result in chat.
total 168
drwx------  1 sandbox sandbox  4096 Dec 22 21:04 .
drwxr-xr-x  1 root    root     4096 Dec 22 20:55 ..
drwxr-xr-x  3 sandbox sandbox  4096 Dec 22 20:55 .agents
drwxr-xr-x  3 sandbox sandbox  4096 Dec 22 20:55 .openclaw
-rw-r--r--  1 sandbox sandbox   600 Dec 22 20:55 AGENTS.md
-rw-------  1 sandbox sandbox    94 Dec 22 20:55 IDENTITY.md
-rw-------  1 sandbox sandbox   547 Dec 22 20:55 SOUL.md
-rw-------  1 sandbox sandbox   275 Dec 22 20:55 USER.md
drwxr-xr-x 17 sandbox sandbox  4096 Dec 22 21:0
[... 1,104 more characters]
~~~~
</details>

## The Ghost

The other worker's notes show a save already submitted for this patient, which may be blocking mine, so I'll retest the final `stop` step and try the save once more rather than reset the shop again.

**exec**

~~~~js
const P=x=>typeof x==="string"?JSON.parse(x):x;
const r=P(await ghost_visit({repair:"repair-mariadb118-libaio",dates:["2026-12-22","2027-12-31","2028-02-29","2032-01-01","2038-01-18","2038-01-19","2038-01-20","2045-06-15","2060-02-29","2072-01-14","2090-12-31","2100-02-28","2106-02-06","2106-02-07"]}));
json(r.days?{ok:r.ok,exit:r.repair?.exit,kept:r.repair?.records_kept,out:r.repair?.output?.slice(-260),days:r.days.map(d=>[d.date,d.alive,d.seconds,d.last_words]),wall:r.stopped_at_the_wall}:r);
json(await ghost_save({patient:"shop",repair:"repair-mariadb118-libaio",died:"2038-01-19",until:"2106-02-06",next_death:"2106-02-07",summary:"Upgraded the database from MariaDB 10.11 to 11.8, whose timestamps last until 2106, and widened three bulk-printing date columns with the same 2038 limit."}));
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"exit":0,"kept":true,"out":"            OK\nPhase 7/8: uninstalling plugins\nPhase 8/8: Running 'FLUSH PRIVILEGES'\nOK\nrow counts match in 81 tables\nfull data dump identical before and after (8f301366e2fa1370f18a4cc230cd88c6777482ecd660ec34ffcf4da63206223d)\n4294967295\n11.8.8-MariaDB-ubu2404","days":[["2026-12-22",true,4.3,null],["2027-12-31",true,5.8,null],["2028-02-29",true,5.7,null],["2032-01-01",true,6,null],["2038-01-18",true,5.9,null],["2038-01-19",true,5.8,null],["2038-01-20",true,5.4,null],["2045-06-15",true,5.5,null],["2060-02-29",true,5.7,null],["2072-01-14",true,5.6,null],["2090-12-31",true,6.3,null],["2100-02-28",true,6.2,null],["2106-02-06",true,5.9,null],["2106-02-07",false,3.8,"/sandbox/mariadb-11.8/sbin/mariadbd got signal 11"]],"wall":[{"to":"mail.fezziwig.example:587","program":"php8.3","attempts":145},{"to":"sentry2.invoicing.co:443","program":"php8.3","attempts":4}]}
{"ok": false, "why": "no gravestone has that date; bury it first"}
~~~~
</details>

## The Ghost

Left alone, your billing system dies on **19 January 2038**. My repair carries it to **6 February 2106** in my own trips, but the sexton hasn't certified that new date.

**The cause:** your database, MariaDB 10.11, counts time in 32 bits, and that count runs out that morning. The database crashes, and customers and invoices go with it. The sexton rebuilt the system and confirmed this death.

**What I changed, on a sealed copy only:** I moved the database to MariaDB 11.8 and widened three date columns used for bulk printing, which had the same limit. A full data dump was identical before and after the upgrade. The copy then passed every check on 13 dates through 6 February 2106, and died on the 7th when the larger count ran out.

**What tried to leave:** on these trips it repeatedly tried to reach your mail server (`mail.fezziwig.example`) and an outside error-reporting service (`sentry2.invoicing.co`). The sealed workshop stopped it all. In real life, that mail could have gone to your customers.

**The sexton's refusal:** it says no gravestone bears the 2038 date, though it had just carved one. Another process was working on the same repair and noted that it had submitted its own save. That may be the reason, but I couldn't confirm it.

**Not tested:**
- Real email delivery, PDF or bulk printing, and payments.
- Your real data. The copy held 6 clients and no invoices before the trips.
- The MariaDB release's signature. I only matched the files to its published checksums.

Your live system is untouched. Before using this there, take a backup and rehearse on a copy of your real data. The package I built is only for Ubuntu 24.04 on ARM, and it's in `repair-mariadb118-libaio/`.
