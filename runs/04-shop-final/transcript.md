## You

Our billing system runs fine today. How long will it live, and can you change that?

## The Ghost

I'll read the ghost skill first, then look at what's in the workshop.

**exec**

~~~~js
const s = await skills.read("ghost"); text(typeof s === "string" ? s : (s.content ?? JSON.stringify(s))); const r = await exec({command:"pwd; ls -la; git log --oneline 2>/dev/null | head; find . -path ./.git -prune -o -path '*/node_modules' -prune -o -type f -print | head -150"}); json(r);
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
[... 5,929 more characters]
~~~~
</details>

## The Ghost

No earlier notes, so this is a first night's work. I'll read the patient's files and start a wide sweep of the decades.

**exec**

~~~~js
const r = await exec({command:["cd /opt/patient; ls -la . app db | head -90","for f in db.sh env.sh probe.py; do echo \"=== $f\"; cat $f; done","uname -m; cat /etc/os-release | head -4; php -v; (mariadbd --version || mysqld --version) 2>&1; du -sh app db; date"].join("\n")}); text(typeof r==="string"?r:JSON.stringify(r).replace(/\\n/g,"\n"));
~~~~

**exec**

~~~~js
text(JSON.stringify(await ghost_visit.describe())); const r = await ghost_visit({patient:"shop",dates:["2026-12-22","2027-01-01","2027-12-31","2028-02-29","2030-01-01","2032-02-29","2035-01-01","2037-01-01","2038-01-18","2038-01-20","2040-01-01","2050-01-01"]}); json(r);
~~~~

<details><summary>Result</summary>

~~~~
{"status":"completed","exitCode":0,"exitSignal":null,"exitReason":"exit","durationMs":392,"aggregated":".:
total 36
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:54 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:30 ..
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:16 app
drwxr-xr-x 6 sandbox sandbox 4096 Dec 22 20:16 db
-rw-r--r-- 1 sandbox sandbox 1197 Dec 22 20:15 db.sh
-rw-r--r-- 1 sandbox sandbox  554 Dec 22 20:15 env.sh
-rw-r--r-- 1 root    root    6533 Dec 22 20:54 probe.py
-rw-r--r-- 1 sandbox sandbox 1969 Dec 22 20:15 seed.php

app:
total 1540
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:16 .
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:54 ..
-rw-r--r--   1 sandbox sandbox     99 Nov 27 20:27 .codacy.yml
-rw-r--r--   1 sandbox sandbox    213 Nov 27 20:27 .editorconfig
-rw-r--r--   1 sandbox sandbox   2627 Dec 22 20:16 .env
-rw-r--r--   1 sandbox sandbox    772 Nov 27 20:27 .env.ci
-rw-r--r--   1 sandbox sandbox    484 Nov 27 20:27 .env.dusk.example
-rw-r--r--   1 sandbox sandbox   2454 Nov 27 20:27 .env.example
-rw-r--r--   1 sandbox sandbox    461 Nov 27 20:27 .env.travis
-rw-r--r--   1 sandbox sandbox    111 Nov 27 20:27 .gitattributes
drwxr-xr-x   4 sandbox sandbox   4096 Nov 27 20:27 .github
-rw-r--r--   1 sandbox sandbox   1083 Nov 27 20:27 .gitignore
-rw-r--r--   1 sandbox sandbox   6067 Nov 27 20:27 .htaccess
-rw-r--r--   1 sandbox sandbox    103 Nov 27 20:27 .prettierrc
-rw-r--r--   1 sandbox sandbox    357 Nov 27 20:27 CODE_OF_CONDUCT.md
-rw-r--r--   1 sandbo
[... 12,332 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"source":"openclaw","name":"ghost_visit","label":"Visit the future","description":"Run the original software on the given future dates, in order, in a brand-new OpenShell sandbox with no network. Returns whether it was alive on each date, what failed, its logs, and everything it tried to send. Optionally applies a repair directory from your workshop first.","parameters":{"type":"object","required":["dates"],"properties":{"patient":{"anyOf":[{"type":"string","const":"shop"},{"type":"string","const":"requests"}],"description":"Which patient: shop (default) or requests"},"dates":{"type":"array","items":{"type":"string","pattern":"^\\d{4}-\\d{2}-\\d{2}$","description":"Date to visit"},"minItems":1,"maxItems":60},"jobs":{"type":"boolean","description":"Also run its scheduled jobs: invoices, reminders, emails. Default true."},"repair":{"type":"string","description":"Directory under /sandbox that contains repair.sh"}}},"callableName":"ghost_visit"}
{"ok": true, "repair": null, "days": [{"date": "2026-12-22", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-22 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-22', 25, 1797926400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}, {"check": "database still answers 
[... 12,901 more characters]
~~~~
</details>

## The Ghost

The database falls somewhere between 18 and 20 January 2038. I'll narrow it to the day, check the years between for shorter failures, and see which newer databases the maintainers offer.

**exec**

~~~~js
const r = await ghost_visit({patient:"shop",dates:["2027-03-14","2027-06-30","2028-12-31","2029-07-01","2031-01-31","2033-05-18","2034-06-15","2036-02-29","2036-12-31","2037-07-01","2037-12-31","2038-01-17","2038-01-18","2038-01-19"]}); text(JSON.stringify({days:r.days?.map(d=>d.alive?[d.date,"alive"]:d), wall:r.stopped_at_the_wall, ok:r.ok, err:r.error}));
~~~~

**exec**

~~~~js
const r = await exec({command:["for u in https://deb.mariadb.org/ https://archive.mariadb.org/ https://mirror.mariadb.org/repo/; do echo \"== $u\"; curl -sSL -m 20 $u | grep -oE 'href=\"[^\"]+\"' | tail -60 | tr '\\n' ' '; done","for v in 11.8 12.3; do echo \"== $v\"; curl -sSL -m 25 https://deb.mariadb.org/$v/ubuntu/dists/noble/main/binary-arm64/Packages.gz | gunzip 2>/dev/null | awk '/^Package: (mariadb-server|mariadb-server-core|mariadb-client-core|mariadb-client|libmariadb3)$/{p=1} p&&/^(Package|Version|Depends|Filename|Size|SHA256):/{print} /^$/{p=0}' | cut -c1-500; done","strings $(command -v mariadbd) | grep -i 'later than'; file -L $(command -v mariadbd); dpkg -l | grep -iE 'mariadb|galera' ; ls /opt/patient/db/ninja | sed 's/.*\\.//' | sort | uniq -c; df -h /sandbox | tail -1; grep -n APP_ENV /opt/patient/app/.env"].join("\n"),timeoutSeconds:150}); text(JSON.stringify(r).replace(/\\n/g,"\n"));
~~~~

<details><summary>Result</summary>

~~~~
{}
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"status":"completed","exitCode":0,"exitSignal":null,"exitReason":"exit","durationMs":3994,"aggregated":"== https://deb.mariadb.org/
href=\"../\" href=\"10.11/\" href=\"10.11.20/\" href=\"10.6/\" href=\"10.6.28/\" href=\"11.4/\" href=\"11.4.14/\" href=\"11.8/\" href=\"11.8.10/\" href=\"12.3/\" href=\"12.3.4/\" href=\"13.0/\" href=\"13.0.2/\" href=\"13.1/\" href=\"13.1.2/\" href=\"13.2/\" href=\"13.2.1/\" href=\"13.rc/\" href=\"13.rolling/\" == https://archive.mariadb.org/
href=\"mariadb-galera-10.0.32/\" href=\"mariadb-galera-10.0.33/\" href=\"mariadb-galera-10.0.34/\" href=\"mariadb-galera-10.0.35/\" href=\"mariadb-galera-10.0.36/\" href=\"mariadb-galera-10.0.37/\" href=\"mariadb-galera-10.0.38/\" href=\"mariadb-galera-10.0.7/\" href=\"mariadb-galera-5.5.25/\" href=\"mariadb-galera-5.5.28/\" href=\"mariadb-galera-5.5.28a/\" href=\"mariadb-galera-5.5.29/\" href=\"mariadb-galera-5.5.32/\" href=\"mariadb-galera-5.5.33a/\" href=\"mariadb-galera-5.5.33a-bak/\" href=\"mariadb-galera-5.5.34/\" href=\"mariadb-galera-5.5.35/\" href=\"mariadb-galera-5.5.36/\" href=\"mariadb-galera-5.5.36a/\" href=\"mariadb-galera-5.5.37/\" href=\"mariadb-galera-5.5.38/\" href=\"mariadb-galera-5.5.39/\" href=\"mariadb-galera-5.5.40/\" href=\"mariadb-galera-5.5.41/\" href=\"mariadb-galera-5.5.42/\" href=\"mariadb-galera-5.5.43/\" href=\"mariadb-galera-5.5.44/\" href=\"mariadb-galera-5.5.45/\" href=\"mariadb-galera-5.5.46/\" href=\"mariadb-galera-5.5.47/\" href=\"mariadb-galera-5.5.48/\" href=\"mariadb-g
[... 3,326 more characters]
~~~~
</details>

## The Ghost

The repository sends me to mirrors I can't reach, so I'll use the archive instead. The second trip came back without any readable days, so I'll run it again and look at the raw answer.

**exec**

~~~~js
const r = await ghost_visit({patient:"shop",dates:["2027-06-30","2028-12-31","2031-01-31","2033-05-18","2036-02-29","2037-12-31","2038-01-18","2038-01-19"]}); text((typeof r)+" "+(typeof r==="string"?r:JSON.stringify(r)).slice(0,400)); const o=typeof r==="string"?JSON.parse(r):r; const days=o.days; if(days) json(days.map(d=>d.alive?[d.date,"alive"]:d)); json(o.stopped_at_the_wall??null);
~~~~

**exec**

~~~~js
const r = await exec({command:["for v in 11.8.10 11.8 12.3.4 12.3; do for b in https://archive.mariadb.org/mariadb-$v/repo/ubuntu https://archive.mariadb.org/repo/$v/ubuntu; do echo \"== $b\"; curl -sSL -m 25 -o /tmp/p.gz -w '%{http_code} %{size_download} %{url_effective}\\n' $b/dists/noble/main/binary-arm64/Packages.gz; gunzip -c /tmp/p.gz 2>/dev/null | awk '/^Package: (mariadb-server|mariadb-server-core|mariadb-client-core|mariadb-client|libmariadb3)$/{p=1} p&&/^(Package|Version|Depends|Filename|Size|SHA256):/{print} /^$/{p=0}' | cut -c1-600; rm -f /tmp/p.gz; done; done"].join("\n"),timeoutSeconds:200}); text(JSON.stringify(r).replace(/\\n/g,"\n"));
~~~~

<details><summary>Result</summary>

~~~~
string {"ok": true, "repair": null, "days": [{"date": "2027-06-30", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-06-30 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": t
[["2027-06-30","alive"],["2028-12-31","alive"],["2031-01-31","alive"],["2033-05-18","alive"],["2036-02-29","alive"],["2037-12-31","alive"],["2038-01-18","alive"],{"date":"2038-01-19","alive":false,"checks":[{"check":"database answers","ok":true,"note":"2038-01-19 08:00:00"},{"check":"owner can log in","ok":true,"note":"200"},{"check":"customer list loads","ok":true,"note":"200"},{"check":"a new invoice can be made","ok":true,"note":"200"},{"check":"the invoice reads back correctly","ok":false,"note":"{\n    \"message\": \"Server Error\"\n}"},{"check":"the nightly jobs run","ok":true,"note":"ok"},{"check":"database still answers afterwards","ok":false,"note":"[False, False, False]"}],"invoices":null,"seconds":3.2,"logs":{"database":"380119  8:00:00 [ERROR] mariadbd got signal 11 ;","web":"[93] [Tue Jan 19 08:00:00 2038] 127.0.0.1:51018 Accepted\n[93] [Tue Jan 19 08:00:00 2038] 127.0.0.1:51018 Closing\n[96] [Tue Jan 19 08:00:00 2038] 127.0.0.1:51024 Accepted\n[96] [Tue Jan 19 08:00:00 2038] 127.0.0.1:51024 Closing","app":["[2038-01-19 08:00:00] production.ERROR: SQLSTATE[HY000]
[... 1,747 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"status":"completed","exitCode":0,"exitSignal":null,"exitReason":"exit","durationMs":4830,"aggregated":"== https://archive.mariadb.org/mariadb-11.8.10/repo/ubuntu
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 2 ms: Couldn't connect to server
302 0 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://archive.mariadb.org/repo/11.8.10/ubuntu
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 2 ms: Couldn't connect to server
302 0 https://hasky.mariadb.org/repo/11.8.10/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://archive.mariadb.org/mariadb-11.8/repo/ubuntu
curl: (7) Failed to connect to mirrors.cicku.me port 443 after 0 ms: Couldn't connect to server
302 0 https://mirrors.cicku.me/mariadb/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://archive.mariadb.org/repo/11.8/ubuntu
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 0 ms: Couldn't connect to server
302 0 https://mariadb.mirror.globo.tech/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://archive.mariadb.org/mariadb-12.3.4/repo/ubuntu
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 0 ms: Couldn't connect to server
302 0 https://hasky.mariadb.org/mariadb-12.3.4/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://archive.mariadb.org/repo/12.3.4/ubuntu
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 0
[... 690 more characters]
~~~~
</details>

## The Ghost

The date is confirmed: alive on 18 January 2038, dead on the 19th, and MariaDB 10.11 doesn't support dates that late. I'm raising it with the sexton and checking other permitted sources for a newer version.

**exec**

~~~~js
const r = await ghost_bury({patient:"shop",died:"2038-01-19",last_good:"2038-01-18",cause:"MariaDB 10.11's signed 32-bit timestamps run out, crashing the database"}); text(typeof r==="string"?r:JSON.stringify(r));
~~~~

**exec**

~~~~js
const r = await exec({command:["cat > /sandbox/notes.md <<'E'","# 2026-12-22 shop","- App: Invoice Ninja, MariaDB 10.11.14 arm64, Ubuntu 24.04. Alive 2038-01-18, dead 2038-01-19 (signal 11; later starts say no dates after 2038).","- ghost_visit returns a JSON STRING: parse it.","- deb./archive.mariadb.org redirect to blocked mirrors for 11.8.10/12.3.4.","E","for u in https://mirror.mariadb.org/repo/11.8/ubuntu https://mirror.mariadb.org/repo/11.8.10/ubuntu https://deb.mariadb.org/11.8.10/ubuntu https://archive.mariadb.org/mariadb-11.8.2/repo/ubuntu https://archive.mariadb.org/mariadb-11.8.3/repo/ubuntu https://archive.mariadb.org/mariadb-11.8.5/repo/ubuntu; do echo \"== $u\"; for i in 1 2 3; do curl -sSL -m 20 -o /tmp/p.gz -w '%{http_code} %{size_download} %{url_effective}\\n' $u/dists/noble/main/binary-arm64/Packages.gz 2>&1; done; done","for s in plucky questing resolute resolute-updates resolute-security devel; do echo \"== ubuntu $s\"; for c in main universe; do curl -sSL -m 60 https://ports.ubuntu.com/ubuntu-ports/dists/$s/$c/binary-arm64/Packages.gz 2>/dev/null | gunzip 2>/dev/null | awk -v RS= '/^Package: (mariadb-server|mariadb-server-core|mariadb-client-core|libc6)\\n/' | grep -E '^(Package|Version|Depends|Filename|Size|SHA256):' | cut -c1-500; done; done"].join("\n"),timeoutSeconds:280}); text(JSON.stringify(r).replace(/\\n/g,"\n"));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 2, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11's signed 32-bit timestamps run out, crashing the database", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11's signed 32-bit timestamps run out, crashing the database"}], "status": "buried"}}
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"status":"completed","exitCode":0,"exitSignal":null,"exitReason":"exit","durationMs":19536,"aggregated":"== https://mirror.mariadb.org/repo/11.8/ubuntu
curl: (7) Failed to connect to mariadb.mirrors.ovh.net port 443 after 2 ms: Couldn't connect to server
302 0 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 0 ms: Couldn't connect to server
302 0 https://mariadb.mirror.globo.tech/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
curl: (7) Failed to connect to mirrors.cicku.me port 443 after 2 ms: Couldn't connect to server
302 0 https://mirrors.cicku.me/mariadb/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== https://mirror.mariadb.org/repo/11.8.10/ubuntu
curl: (7) Failed to connect to mariadb.mirrors.ovh.net port 443 after 1 ms: Couldn't connect to server
302 0 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
curl: (7) Failed to connect to mariadb.mirrors.ovh.net port 443 after 2 ms: Couldn't connect to server
302 0 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 1 ms: Couldn't connect to server
302 0 https://mariadb.mirror.globo.tech/mariadb-11.8.10/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
== ht
[... 13,104 more characters]
~~~~
</details>

## The Ghost

The sexton confirmed the grave date as 19 January 2038, and Ubuntu's archive has MariaDB 11.8.3, which needs only libraries already installed. I'm building a repair from it that compares every row before and after the upgrade.

**exec**

~~~~js
const repair = String.raw`#!/bin/bash
# Upgrade the shop's database engine from MariaDB 10.11 to 11.8 (64-bit builds store timestamps up to 2106).
set -euo pipefail
R=$PWD; B=/sandbox/bin; S=<redacted>; D=/sandbox/db; T=$(mktemp -d)
sha256sum -c SHA256SUMS
dump(){ mariadb-dump --no-defaults -uroot -S $S --no-create-info --skip-extended-insert --order-by-primary --hex-blob --skip-comments --single-transaction ninja | grep '^INSERT' > "$1" || [ $? = 1 ]; }
stopdb(){ P=$(cat /tmp/patient-db.pid); mariadb-admin --no-defaults -uroot -S $S shutdown; for i in $(seq 600); do kill -0 $P 2>/dev/null || return 0; sleep 0.1; done; echo "database did not stop"; exit 1; }
# 1. Old engine: record every row, then shut down fully so the new engine may open the files.
DATA=$D bash /opt/patient/db.sh start
dump $T/before.sql
mariadb --no-defaults -uroot -S $S -e "set global innodb_fast_shutdown=0"
stopdb
# 2. Install the new engine beside the old one.
mkdir -p $B; for d in debs/*.deb; do dpkg-deb -x "$d" $B; done
cp $R/db.sh /sandbox/db.sh
# 3. New engine: maintainers' own upgrade program, then compare every row.
DATA=$D bash /sandbox/db.sh start
PATH=$B/usr/bin:$PATH $B/usr/bin/mariadb-upgrade --no-defaults -uroot -S $S > $T/upgrade.log 2>&1 || { tail -30 $T/upgrade.log; exit 1; }
dump $T/after.sql
cmp $T/before.sql $T/after.sql
echo "rows compared: $(wc -l < $T/before.sql), all identical"
mariadb --no-defaults -uroot -S $S -Nse "select version()"
stopdb
rm -rf $T
`;
const r = await exec({command:["set -e; mkdir -p /sandbox/repair-mariadb118/debs; cd /sandbox/repair-mariadb118",
"curl -sSL https://ports.ubuntu.com/ubuntu-ports/dists/questing/universe/binary-arm64/Packages.gz | gunzip > /tmp/P; curl -sSL https://ports.ubuntu.com/ubuntu-ports/dists/questing/main/binary-arm64/Packages.gz | gunzip >> /tmp/P",
": > SHA256SUMS; for p in mariadb-server-core mariadb-client-core mariadb-client mariadb-server; do awk -v RS= -v p=$p '$0 ~ \"^Package: \" p \"\\n\"' /tmp/P > /tmp/one; f=$(sed -n 's/^Filename: //p' /tmp/one | head -1); h=$(sed -n 's/^SHA256: //p' /tmp/one | head -1); curl -sSfL -o debs/$(basename $f) https://ports.ubuntu.com/ubuntu-ports/$f; echo \"$h  debs/$(basename $f)\" >> SHA256SUMS; done; sha256sum -c SHA256SUMS",
"cat > repair.sh <<'EOFR'\n"+repair+"EOFR",
"sed -e 's|^D=.*|B=<redacted>; export PATH=$B/bin:$B/sbin:$PATH; D=${DATA:-/sandbox/db}; S=/tmp/patient-db.sock|' -e 's|nohup mariadbd --no-defaults|nohup $B/sbin/mariadbd --no-defaults --basedir=$B --plugin-dir
[... 568 more characters]
~~~~

<details><summary>Result</summary>

~~~~
{"status":"completed","exitCode":0,"exitSignal":null,"exitReason":"exit","durationMs":4385,"aggregated":"debs/mariadb-server-core_11.8.3-1build1_arm64.deb: OK
debs/mariadb-client-core_11.8.3-1build1_arm64.deb: OK
debs/mariadb-client_11.8.3-1build1_arm64.deb: OK
debs/mariadb-server_11.8.3-1build1_arm64.deb: OK
#!/bin/bash
# db.sh init|start|stop ; private MariaDB on a socket inside $DATA. Honours FAKETIME if set by the caller.
B=<redacted>; export PATH=$B/bin:$B/sbin:$PATH; D=${DATA:-/sandbox/db}; S=<redacted>
case $1 in
 init) mkdir -p $D; mariadb-install-db --no-defaults --datadir=$D --auth-root-authentication-method=normal --skip-test-db >/dev/null;;
 start) [ -S $S ] && mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && exit 0; rm -f $S
  nohup $B/sbin/mariadbd --no-defaults --basedir=$B --plugin-dir=$B/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 100); do mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && break; sleep 0.1; done
  mariadb --no-defaults -uroot -S $S -e \"create database if not exists ninja; create user if not exists ninja@'%' identified by 'ninja'; create user if not exists ninja@localhost identified by 'ninja'; grant all on ninja.* to ninja@'%'; grant all on ninja.* to ninja@localhost\" || { tail -20 /tmp/patient-db.log; exit 1; };;
 stop) mariadb-admin --no-defaul
[... 1,914 more characters]
~~~~
</details>

## The Ghost

The new engine runs here with no missing libraries. Now I'll test the repair on a fresh copy, through 2038 and up to the new limit in February 2106.

**exec**

~~~~js
const o = JSON.parse(await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2026-12-22","2027-01-01","2038-01-18","2038-01-19","2038-01-20","2040-02-29","2050-01-01","2060-01-01","2070-01-01","2080-02-29","2090-01-01","2100-03-01","2106-02-06","2106-02-07","2106-02-08"]})); json({ok:o.ok,error:o.error,repair:o.repair,days:o.days?.map(d=>d.alive?[d.date,"alive",d.invoices]:d),wall:o.stopped_at_the_wall});
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"repair":{"exit":0,"output":"debs/mariadb-server-core_11.8.3-1build1_arm64.deb: OK\ndebs/mariadb-client-core_11.8.3-1build1_arm64.deb: OK\ndebs/mariadb-client_11.8.3-1build1_arm64.deb: OK\ndebs/mariadb-server_11.8.3-1build1_arm64.deb: OK\nrows compared: 1501, all identical\n11.8.3-MariaDB-1build1 from Ubuntu","records":{"clients":"6","invoices":"0","recurring_invoices":"6","payments":"0","users":"1","companies":"1","total billed":"NULL"},"records_kept":true},"days":[["2026-12-22","alive","1"],["2027-01-01","alive","8"],["2038-01-18","alive","15"],["2038-01-19","alive","22"],["2038-01-20","alive","29"],["2040-02-29","alive","36"],["2050-01-01","alive","43"],["2060-01-01","alive","50"],["2070-01-01","alive","57"],["2080-02-29","alive","64"],["2090-01-01","alive","71"],["2100-03-01","alive","78"],["2106-02-06","alive","85"],["2106-02-07","alive","92"],["2106-02-08","alive","99"]],"wall":[{"to":"mail.fezziwig.example:587","program":"php8.3","attempts":169},{"to":"sentry2.invoicing.co:443","program":"php8.3","attempts":2}]}
~~~~
</details>

## The Ghost

The repair holds through 2038, but the output still runs past February 2106, which I don't trust. I'm checking the recorded times and testing further out.

**exec**

~~~~js
const p="<redacted>"; const show=o=>json({ok:o.ok,error:o.error,rep:o.repair?.exit,days:o.days?.map(d=>d.alive?[d.date,"alive",d.checks.filter(c=>/answers|reads/.test(c.check)).map(c=>c.note)]:d)});
show(JSON.parse(await ghost_visit({patient:"shop",repair:p,dates:["2106-02-08"]})));
show(JSON.parse(await ghost_visit({patient:"shop",repair:p,dates:["2106-02-06","2106-02-07","2106-02-08","2106-03-01","2107-01-01","2120-01-01","2155-12-31","2156-01-01","2200-01-01"]})));
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"rep":0,"days":[{"date":"2106-02-08","alive":false,"checks":[{"check":"database answers","ok":false,"note":"Printing to addr2line failed\n/sandbox/bin/usr/sbin/mariadbd(my_print_stacktrace+0x30)[0xb563cb915318]\n/sandbox/bin/usr/sbin/mariadbd(handle_fatal_signal+0x3b4)[0xb563cb3ce3c0]\nlinux-vdso.so.1(__kernel_rt_sigreturn+0x0)[0xfa83e25ff8f8]\nWriting a core file...\nWorking directory at /sandbox/db\nResource "},{"check":"owner can log in","ok":false,"note":"HTTP 500 {\n    \"message\": \"Server Error\"\n}"},{"check":"the nightly jobs run","ok":true,"note":"ok"},{"check":"database still answers afterwards","ok":false,"note":"[False, False, False]"}],"invoices":null,"seconds":13.8,"logs":{"database":"060208  8:00:00 [ERROR] /sandbox/bin/usr/sbin/mariadbd got signal 11 ;\n\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u000
[... 4,795 more characters]
~~~~
</details>

## The Ghost

My suspicion was right: a database that's already running gets past the limit, but one started after it crashes. I'll test cold starts on each side, and retry the trip that failed.

**exec**

~~~~js
const p="<redacted>"; const out=[]; for (const ds of [["2106-02-06"],["2106-02-07"],["2106-02-06","2106-02-07","2106-02-08","2107-01-01","2120-01-01"]]) { const raw=await ghost_visit({patient:"shop",repair:p,dates:ds}); let o; try{o=JSON.parse(raw)}catch(e){text(String(raw).slice(0,500));continue} text(JSON.stringify({asked:ds,ok:o.ok,error:o.error,keys:Object.keys(o),days:o.days?.map(d=>[d.date,d.alive,d.checks.map(c=>c.check+": "+(c.ok?"ok ":"FAIL ")+String(c.note).replace(/\0/g,"").slice(0,130)), (d.last_words||"").replace(/\0/g,"").slice(0,100)])})); }
~~~~

<details><summary>Result</summary>

~~~~
{"asked":["2106-02-06"],"ok":true,"keys":["ok","repair","days","stopped_at_the_wall","id","seconds"],"days":[["2106-02-06",true,["database answers: ok 2106-02-06 08:00:10","owner can log in: ok 200","customer list loads: ok 200","a new invoice can be made: ok 200","the invoice reads back correctly: ok ('2106-02-06', 25, 4294886400)","the nightly jobs run: ok ok","database still answers afterwards: ok [True, True, True]"],""]]}
{"asked":["2106-02-07"],"ok":true,"keys":["ok","repair","days","stopped_at_the_wall","id","seconds"],"days":[["2106-02-07",false,["database answers: FAIL Printing to addr2line failed\n/sandbox/bin/usr/sbin/mariadbd(my_print_stacktrace+0x30)[0xb0fa22f15318]\n/sandbox/bin/usr/sbin/mariad","owner can log in: FAIL HTTP 500 {\n    \"message\": \"Server Error\"\n}","the nightly jobs run: ok ok","database still answers afterwards: FAIL [False, False, False]"],"/sandbox/bin/usr/sbin/mariadbd got signal 11"]]}
{"asked":["2106-02-06","2106-02-07","2106-02-08","2107-01-01","2120-01-01"],"ok":true,"keys":["ok","repair","days","stopped_at_the_wall","id","seconds"],"days":[["2106-02-06",true,["database answers: ok 2106-02-06 08:00:10","owner can log in: ok 200","customer list loads: ok 200","a new invoice can be made: ok 200","the invoice reads back correctly: ok ('2106-02-06', 25, 4294886400)","the nightly jobs run: ok ok","database still answers afterwards: ok [True, True, True]"],""],["2106-02-07",true,["database answers: ok 1970-01-01 01:31:44","owner can log in:
[... 1,164 more characters]
~~~~
</details>

## The Ghost

The running database's clock falls back to 1970 on 7 February 2106, and a restart that day crashes even though the health check passes. I'm checking a cold start on that date and a few years around it next.

**exec**

~~~~js
const p="<redacted>"; let good=true; for (const ds of [["2038-01-19"],["2027-12-31","2032-02-29","2036-12-31","2038-01-19","2038-02-01","2039-06-30","2042-12-31","2046-05-15","2055-07-01","2065-12-31","2075-03-31","2085-10-10","2095-12-31","2099-12-31","2100-02-28","2105-12-31","2106-02-06"]]) { const o=JSON.parse(await ghost_visit({patient:"shop",repair:p,dates:ds})); const bad=(o.days||[]).filter(d=>!d.alive); if(!o.ok||bad.length||(o.days||[]).length!==ds.length) good=false; text(JSON.stringify({ok:o.ok,error:o.error,days:o.days?.map(d=>[d.date,d.alive]),bad:JSON.stringify(bad).slice(0,1500),repair:o.repair?.output?.slice(-120)})); }
if(good){ const s=await ghost_save({patient:"shop",died:"2038-01-19",repair:p,until:"2106-02-06",next_death:"2106-02-07",summary:"Upgraded the database engine from MariaDB 10.11.14 to 11.8.3, whose timestamps last until February 2106. No application code changed."}); text(typeof s==="string"?s.replace(/\0/g,""):JSON.stringify(s)); }
await exec({command:["cat >> /sandbox/notes.md <<'E'","- Repair: /sandbox/repair-mariadb118 (MariaDB 11.8.3 debs from Ubuntu questing on ports.ubuntu.com; libs fit noble). Dumps of app DB before/after identical, 1501 rows.","- After repair: cold start alive 2106-02-06, crashes 2106-02-07 (signal 11). An already-running DB passes the probe after that, but its clock wraps to 1970 and created_at is 0.","E"].join("\n")});
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"days":[["2038-01-19",true]],"bad":"[]","repair":"K\ndebs/mariadb-server_11.8.3-1build1_arm64.deb: OK\nrows compared: 1501, all identical\n11.8.3-MariaDB-1build1 from Ubuntu"}
{"ok":true,"days":[["2027-12-31",true],["2032-02-29",true],["2036-12-31",true],["2038-01-19",true],["2038-02-01",true],["2039-06-30",true],["2042-12-31",true],["2046-05-15",true],["2055-07-01",true],["2065-12-31",true],["2075-03-31",true],["2085-10-10",true],["2095-12-31",true],["2099-12-31",true],["2100-02-28",true],["2105-12-31",true],["2106-02-06",true]],"bad":"[]","repair":"K\ndebs/mariadb-server_11.8.3-1build1_arm64.deb: OK\nrows compared: 1501, all identical\n11.8.3-MariaDB-1build1 from Ubuntu"}
{"ok": false, "why": "2106-02-07 isn't a death: moving clock alive=True, cold start alive=False"}
~~~~
</details>

## The Ghost

The sexton won't engrave 7 February 2106 as a death, because a database already running that day still passes the check. That's a fair ruling, so I'll save only the last good day.

**exec**

~~~~js
const s=await ghost_save({patient:"shop",died:"2038-01-19",repair:"/sandbox/repair-mariadb118",until:"2106-02-06",summary:"Upgraded the database engine from MariaDB 10.11.14 to 11.8.3, whose timestamps last until February 2106. No application code changed."}); text(typeof s==="string"?s.replace(/\0/g,""):JSON.stringify(s)); await exec({command:"echo '- ghost_save with next_death 2106-02-07 refused (moving clock alive, cold start dead); saved until 2106-02-06 without it.' >> /sandbox/notes.md"});
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 2, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11's signed 32-bit timestamps run out, crashing the database", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11's signed 32-bit timestamps run out, crashing the database"}, {"date": "2106-02-06", "dead": false, "last_good": "2106-02-06", "records": {"clients": "6", "invoices": "0", "recurring_invoices": "6", "payments": "0", "users": "1", "companies": "1", "total billed": "NULL"}, "last_words": null, "repair": "68a85278748c", "summary": "Upgraded the database engine from MariaDB 10.11.14 to 11.8.3, whose timestamps last until February 2106. No application code changed.", "alive_at": ["2026-12-22", "2038-01-19", "2072-01-28", "2106-02-06"]}], "status": "spared", "spared_until": "2106-02-06"}}
~~~~
</details>

## The Ghost

Your billing system dies on **19 January 2038**, and yes, that can be changed: in a sealed copy, my repair carried it to **6 February 2106**. I haven't touched your live system.

**Cause:** your database, MariaDB 10.11, counts time in a number that runs out that day. It crashes, and Invoice Ninja goes down with it. The sexton rebuilt the system and confirmed the date.

**What tried to leave:** on the trips, it kept trying to reach your mail server (`mail.fezziwig.example`), 97 times on the first alone. It also tried an outside address, `sentry2.invoicing.co`. All of it was stopped at the wall, and I didn't see what the messages said.

**Repair:** I upgraded the database to MariaDB 11.8.3 and left the application code alone. All 1,501 rows in the shop's database were identical before and after the upgrade. The sexton then rebuilt it, applied the repair and confirmed it alive on 6 February 2106.

**What comes next:** on 7 February 2106 the new database reaches its own limit. If it's restarted that day, it crashes. If it's already running, the health check still passes, but its clock falls back to 1970 and new invoices get a blank creation time. The sexton wouldn't carve that as a death, so the stone says only "spared until 6 February 2106".

**Not tested:**
- I sampled days, not every day, and used only the health check: login, customers, invoices and nightly jobs. Real email delivery, payments and PDFs weren't checked.
- The copy held 6 customers and no existing invoices, so rehearse on a full copy of your real data.
- The trips move only the clock. They can't show hardware wear, expired outside services or security holes.

**Before you go live:** take a backup, because going back to 10.11 means restoring it. I used Ubuntu's 11.8.3 package because MariaDB's own download mirrors were blocked here. For the real upgrade, install the latest 11.8 release from MariaDB (11.8.10 is listed) so you get its later fixes; I haven't tested that version.

The repair is in `/sandbox/repair-mariadb118`. It's written for the workshop's paths, so don't run it as is on your live server.
