## You

Our billing system runs fine today. How long will it live, and can you change that?

## The Ghost

I'll read the haunting rules first, and see what lies in the workshop.

**exec**

~~~~js
const s = await skills.read("ghost"); text(typeof s==="string"?s:(s.content??JSON.stringify(s))); const r = await exec({command:"pwd; ls -la; git log --oneline 2>/dev/null | head; find . -path ./.git -prune -o -path '*/node_modules' -prune -o -type f -print | head -150"}); json(r); for (const t of [ghost_visit,ghost_bury,ghost_save]) json(await t.describe());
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
[... 8,745 more characters]
~~~~
</details>

## The Ghost

No earlier notes lie here. I'll examine the patient and take the first wide walk through the years.

**exec**

~~~~js
json(await exec({command:"cd /opt/patient; ls -la . app db; cat db.sh env.sh probe.py; cat app/composer.json | head -80; cat app/.env; uname -m; cat /etc/os-release; php -v; which mariadbd mysqld; mariadbd --version; dpkg -l | grep -iE 'maria|mysql|php'"}))
~~~~

**exec**

~~~~js
json(await ghost_visit({patient:"shop",dates:["2026-12-22","2027-06-15","2028-02-29","2029-06-15","2030-06-15","2032-06-15","2034-06-15","2036-06-15","2037-06-15","2038-01-18","2038-01-20","2040-06-15","2050-06-15","2070-06-15","2100-06-15"]}))
~~~~

<details><summary>Result</summary>

~~~~
.:
total 36
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:35 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:30 ..
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:16 app
drwxr-xr-x 6 sandbox sandbox 4096 Dec 22 20:16 db
-rw-r--r-- 1 sandbox sandbox 1197 Dec 22 20:15 db.sh
-rw-r--r-- 1 sandbox sandbox  554 Dec 22 20:15 env.sh
-rw-r--r-- 1 root    root    6254 Dec 22 20:30 probe.py
-rw-r--r-- 1 sandbox sandbox 1969 Dec 22 20:15 seed.php

app:
total 1540
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:16 .
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:35 ..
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
-rw-r--r--   1 sandbox sandbox   7729 Nov 27 20:27 CONTRIBUTING.md
-rw-r--r--   1 sandbox sandbox   3891 Nov 27 20:27 LICENSE
[... 20,490 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": null, "days": [{"date": "2026-12-22", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-22 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-22', 25, 1797926401)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "1", "seconds": 2.4}, {"date": "2027-06-15", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-06-15 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2027-06-15', 25, 1813046400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "8", "seconds": 4.2}, {"date": "2028-02-29", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2028-02-29 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2028-02-29', 25, 1835424000)"}, {"check": "the nightly jobs run", "ok": 
[... 16,410 more characters]
~~~~
</details>

## The Ghost

The shadow falls between 18 and 20 January 2038, and the database is what falls. I'll narrow it to a day, check the ordinary days before it, and see what newer databases can be had.

**exec**

~~~~js
const r=await ghost_visit({patient:"shop",dates:["2026-12-31","2027-01-01","2027-12-31","2028-01-01","2028-12-31","2029-12-31","2031-12-31","2032-02-29","2033-06-15","2035-06-15","2036-02-29","2036-12-31","2037-12-31","2038-01-17","2038-01-18","2038-01-19"]}); json({ok:r.ok,days:(r.days||[]).map(d=>({date:d.date,alive:d.alive,bad:d.checks.filter(c=>!c.ok),db:d.logs?.database})),wall:r.stopped_at_the_wall,error:r.error});
~~~~

**exec**

~~~~js
json(await exec({command:"curl -sS -m 20 https://deb.mariadb.org/ | sed 's/<[^>]*>//g' | grep -v '^ *$' | head -60; for v in 11.8 12.3; do echo == $v; curl -sSL -m 30 https://deb.mariadb.org/$v/ubuntu/dists/noble/main/binary-arm64/Packages.gz | gunzip 2>/dev/null | awk '/^Package: (mariadb-server|mariadb-server-core|mariadb-client-core|mariadb-client|libmariadb3|mariadb-common)$/{p=1} p{print} /^$/{p=0}' | grep -E '^(Package|Version|Filename|Size|SHA256|Depends):'; done; df -h /sandbox | tail -1; ldd /usr/sbin/mariadbd; grep -rn 'sentry2.invoicing.co' /opt/patient/app/config /opt/patient/app/app | head; cat /opt/patient/seed.php"}))
~~~~

<details><summary>Result</summary>

~~~~
{"days":[]}
~~~~
</details>

<details><summary>Result</summary>

~~~~
301 Moved Permanently

301 Moved Permanently
nginx


== 11.8
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 0 ms: Couldn't connect to server
== 12.3
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 0 ms: Couldn't connect to server
overlay          30G  5.3G   23G  19% /
	linux-vdso.so.1 (0x0000e932af25a000)
	libpcre2-8.so.0 => /lib/aarch64-linux-gnu/libpcre2-8.so.0 (0x0000e932ace60000)
	libcrypt.so.1 => /lib/aarch64-linux-gnu/libcrypt.so.1 (0x0000e932ace10000)
	liburing.so.2 => /lib/aarch64-linux-gnu/liburing.so.2 (0x0000e932acde0000)
	libnuma.so.1 => /lib/aarch64-linux-gnu/libnuma.so.1 (0x0000e932acdb0000)
	libsystemd.so.0 => /lib/aarch64-linux-gnu/libsystemd.so.0 (0x0000e932accb0000)
	libz.so.1 => /lib/aarch64-linux-gnu/libz.so.1 (0x0000e932acc70000)
	libssl.so.3 => /lib/aarch64-linux-gnu/libssl.so.3 (0x0000e932acba0000)
	libcrypto.so.3 => /lib/aarch64-linux-gnu/libcrypto.so.3 (0x0000e932ac710000)
	libstdc++.so.6 => /lib/aarch64-linux-gnu/libstdc++.so.6 (0x0000e932ac480000)
	libm.so.6 => /lib/aarch64-linux-gnu/libm.so.6 (0x0000e932ac3d0000)
	libgcc_s.so.1 => /lib/aarch64-linux-gnu/libgcc_s.so.1 (0x0000e932ac390000)
	libc.so.6 => /lib/aarch64-linux-gnu/libc.so.6 (0x0000e932ac1d0000)
	/lib/ld-linux-aarch64.so.1 (0x0000e932af210000)
	libcap.so.2 => /lib/aarch64-linux-gnu/libcap.so.2 (0x0000e932ac1a0000)
	libgcrypt.so.20 => /lib/aarch64-linux-gnu/libgcrypt.so.20 (0x0000e932ac090000)
	liblz4.so.1 => /lib/aarch64-linux-gnu/liblz4.so.1 (0x00
[... 2,367 more characters]
~~~~
</details>

## The Ghost

The visit came back empty, so I'll repeat it and read the raw answer. The package site redirects to a mirror I can't reach, so I'll use the permitted archive directly.

**exec**

~~~~js
const r=await ghost_visit({patient:"shop",dates:["2026-12-31","2027-12-31","2028-12-31","2031-12-31","2032-02-29","2036-12-31","2037-12-31","2038-01-18","2038-01-19"]}); if(r.days) json({ok:r.ok,days:r.days.map(d=>({date:d.date,alive:d.alive,bad:d.checks.filter(c=>!c.ok),db:d.logs?.database})),wall:r.stopped_at_the_wall}); else json(r);
~~~~

**exec**

~~~~js
json(await exec({command:"curl -sS -m 20 https://archive.mariadb.org/ | grep -oE 'mariadb-1[12]\\.[0-9]+(\\.[0-9]+)?/' | sort -uV | tail -50; for v in 11.8 12.3; do echo == $v; curl -sSI -m 20 https://archive.mariadb.org/mariadb-$v/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz | head -5; done"}))
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": null, "days": [{"date": "2026-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-31', 25, 1798704000)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "7", "seconds": 3.3}, {"date": "2027-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2027-12-31', 25, 1830240000)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "14", "seconds": 3.2}, {"date": "2028-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2028-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2028-12-31', 25, 1861862400)"}, {"check": "the nightly jobs run", "ok":
[... 3,304 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
== 11.8
HTTP/1.1 301 Moved Permanently
content-length: 0
location: https://mirror.mariadb.org/repo/11.8/ubuntu/dists/noble/main/binary-arm64/Packages.gz
x-openshell-request-id: 59fef397-fe08-4341-a93c-ee74a605b40a

== 12.3
HTTP/1.1 301 Moved Permanently
content-length: 0
location: https://mirror.mariadb.org/repo/12.3/ubuntu/dists/noble/main/binary-arm64/Packages.gz
x-openshell-request-id: 147b0c4b-5cdc-4f51-8862-ace4d2777205
~~~~
</details>

## The Ghost

On 19 January 2038 the checks passed but the new invoice got a creation time of zero and the final count failed, so I'm walking that threshold again and reproducing the crash.

**exec**

~~~~js
for (const ds of [["2038-01-18","2038-01-19","2038-01-20"],["2038-01-19"],["2038-01-18","2038-01-19","2038-01-20"]]) { const r=await ghost_visit({patient:"shop",dates:ds}); if(r.days||r.ok!==undefined) json({id:r.id,days:r.days?.map(d=>({date:d.date,alive:d.alive,inv:d.invoices,checks:d.checks.map(c=>[c.check,c.ok,c.note]),db:d.logs?.database})),error:r.error}); else json(r); }
~~~~

**exec**

~~~~js
json(await exec({command:"cd /sandbox; ls /usr/lib/*/faketime; (timeout 120 python3 /opt/patient/probe.py --fresh --jobs 2038-01-18 2038-01-19 | head -c 5000); echo; echo ---DBLOG; head -c 6000 /tmp/patient-db.log; echo ---ARCHIVE; curl -sS -m 20 https://archive.mariadb.org/ | sed 's/<[^>]*>/ /g' | grep -E '1[12]\\.' | tail -40",timeoutSeconds:170}))
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": null, "days": [{"date": "2038-01-18", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2038-01-18 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2038-01-18', 25, 2147414400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "7", "seconds": 4.0}, {"date": "2038-01-19", "alive": false, "checks": [{"check": "database answers", "ok": true, "note": "2038-01-19 08:00:00"}, {"check": "owner can log in", "ok": false, "note": "HTTP 500 {\n    \"message\": \"Server Error\"\n}"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": null, "seconds": 1.5, "logs": {"database": "380119  8:00:00 [ERROR] mariadbd got signal 11 ;", "web": "[95] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54162 Closed without sending a request; it was probably just an unused speculative preconnection\n[95] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54162 Closing\n[95] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54164 Accepted\n[95] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54164 Closing", "app": ["[2038-01-19 08:00:00] production.ERROR: SQLSTATE[HY000] [2002] Connection refused (Connection: mysql, Host: 127.0.0.1, Port: 3306, Database: ninja, SQL: select * from `quotes` where `is_deleted` = 0 and `status_id` in (2) and `de
[... 12,656 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
libfaketime.so.1
libfaketimeMT.so.1
2038-01-18 alive
2038-01-19 DEAD
{"repair": null, "days": [{"date": "2038-01-18", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2038-01-18 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2038-01-18', 25, 2147414400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "7", "seconds": 3.7}, {"date": "2038-01-19", "alive": false, "checks": [{"check": "database answers", "ok": true, "note": "2038-01-19 08:00:00"}, {"check": "owner can log in", "ok": false, "note": "HTTP 500 {\n    \"message\": \"Server Error\"\n}"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": null, "seconds": 1.6, "logs": {"database": "380119  7:59:59 [ERROR] mariadbd got signal 11 ;", "web": "[312] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54142 Closed without sending a request; it was probably just an unused speculative preconnection\n[312] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54142 Closing\n[312] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54156 Accepted\n[312] [Tue Jan 19 08:00:00 2038] 127.0.0.1:54156 Closing", "app": ["[2038-01-19 08:00:00] production.ERROR: SQLSTATE[HY000] [2002] Connection refused (Connection: mysql, Host: 127.0.0.1, Port: 3306, Database: ninja, SQL: select * from `
[... 5,807 more characters]
~~~~
</details>

## The Ghost

The same fall, four times in five: MariaDB 10.11 cannot carry time past 03:14:07 UTC on 19 January 2038. I'll put that claim to the sexton and look properly at the archive.

**exec**

~~~~js
json(await ghost_bury({patient:"shop",died:"2038-01-19",last_good:"2038-01-18",cause:"MariaDB 10.11 stores timestamps in 32 bits; they ran out"}))
~~~~

**exec**

~~~~js
json(await exec({command:"cat > notes.md <<'E'\n# 2026-12-22 shop\n- Original: last good 2038-01-18, dead 2038-01-19 (one of 5 visits to the 19th passed checks, but created_at=0 and db gone by the end).\n- Cause: MariaDB 10.11.14 32-bit TIMESTAMP max 2038-01-19 03:14:07 UTC.\n- Outbound attempts: mail.fezziwig.example:587, sentry2.invoicing.co:443 (default sentry_dsn in config/ninja.php)\n- deb.mariadb.org and archive /repo/ redirect to blocked mirror.mariadb.org\nE\ncurl -sSi -m 20 https://archive.mariadb.org/ | head -c 1500; for v in 11.8.3 11.8.5 11.8.6 11.8.8 12.3.1 12.3.2; do echo; echo == $v; curl -sSI -m 15 https://archive.mariadb.org/mariadb-$v/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz | head -4; done; for u in https://deb.mariadb.org/11.8.3/ubuntu/dists/noble/Release https://deb.mariadb.org/11.8/ubuntu/dists/noble/Release; do curl -sSI -m 15 $u | head -4; done; curl -sS -m 40 http://ports.ubuntu.com/ubuntu-ports/dists/ | grep -oE 'href=\"[a-z-]+/' | sort -u"}))
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 2, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 stores timestamps in 32 bits; they ran out", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 stores timestamps in 32 bits; they ran out"}], "status": "buried"}}
~~~~
</details>

<details><summary>Result</summary>

~~~~
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/
cache-control: no-cache
x-openshell-request-id: 2ec92e56-bba3-4d2e-96e1-79501ef687fa


== 11.8.3
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/mariadb-11.8.3/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
cache-control: no-cache

== 11.8.5
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/mariadb-11.8.5/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
cache-control: no-cache

== 11.8.6
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/mariadb-11.8.6/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
cache-control: no-cache

== 11.8.8
HTTP/1.1 200 OK
server: nginx
date: Tue, 22 Dec 2026 20:50:37 GMT
content-type: application/octet-stream

== 12.3.1
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/mariadb-12.3.1/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
cache-control: no-cache

== 12.3.2
HTTP/1.1 302 Found
content-length: 0
location: https://hasky.mariadb.org/mariadb-12.3.2/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
cache-control: no-cache
HTTP/1.1 301 Moved Permanently
Server: nginx
Date: Tue, 22 Dec 2026 20:50:38 GMT
Content-Type: text/html
HTTP/1.1 301 Moved Permanently
Server: nginx
Date: Tue, 22 Dec 2026 20:50:39 GMT
Content-Type: text/html
curl: (7) Failed to connect to ports.ubuntu.com port 80 after 117 ms: Couldn't connect to s
[... 5 more characters]
~~~~
</details>

## The Ghost

The stone is confirmed. The archive does hold MariaDB 11.8.8, a long-term release built for this very system, so I'll fetch it and check its seals.

**exec**

~~~~js
json(await exec({command:`mkdir -p dl && cd dl
for v in 11.8.9 11.8.10 11.8.11 12.3.3 12.3.4 12.3.5; do echo $v $(curl -sS -o /dev/null -w '%{http_code}' -m 15 https://archive.mariadb.org/mariadb-$v/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz); done
R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu
for f in Release InRelease Release.gpg; do curl -sS -m 30 -o $f -w "$f %{http_code}\\n" $R/dists/noble/$f; done
curl -sS -m 30 -o Packages.gz $R/dists/noble/main/binary-arm64/Packages.gz
echo index hash; sha256sum Packages.gz; grep 'main/binary-arm64/Packages.gz' Release
gunzip -kf Packages.gz
which gpgv gpg; ls /usr/share/keyrings
python3 - <<'E'
import re,subprocess,hashlib
R='https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu/'
for p in open('Packages').read().split('\\n\\n'):
    d=dict(re.findall(r'^([\\w-]+): (.*)$',p,re.M))
    if d.get('Package') in('mariadb-server','mariadb-server-core','mariadb-client','mariadb-client-core','libmariadb3','mariadb-common'):
        f=d['Filename'].split('/')[-1]
        r=subprocess.run(['curl','-sS','-m','100','-o',f,R+d['Filename']],capture_output=True,text=True)
        h=hashlib.sha256(open(f,'rb').read()).hexdigest()
        print(d['Package'],d['Version'],d['Size'],'HASH OK' if h==d.get('SHA256') else 'HASH BAD',d.get('Depends'),r.stderr)
E
mkdir -p x; for f in *.deb; do dpkg-deb -x $f x; done
ls x/usr/sbin x/usr/bin; ldd x/usr/sbin/mariadbd | grep -i 'not found'; x/usr/sbin/mariadbd --no-defaults --version; du -sh x x/usr/*`,timeoutSeconds:240}))
~~~~

<details><summary>Result</summary>

~~~~
11.8.9 302
11.8.10 302
11.8.11 302
12.3.3 302
12.3.4 302
12.3.5 302
Release 302
InRelease 302
Release.gpg 302
index hash
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Packages.gz

gzip: Packages.gz: unexpected end of file
/usr/bin/gpgv
/usr/bin/gpg
ubuntu-archive-keyring.gpg
ubuntu-archive-removed-keys.gpg
ubuntu-cloudimage-keyring.gpg
ubuntu-cloudimage-removed-keys.gpg
ubuntu-master-keyring.gpg
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'Packages'
dpkg-deb: error: failed to read archive '*.deb': No such file or directory
ls: cannot access 'x/usr/sbin': No such file or directory
ls: cannot access 'x/usr/bin': No such file or directory
ldd: x/usr/sbin/mariadbd: No such file or directory
/bin/sh: 21: x/usr/sbin/mariadbd: not found
4.0K	x
du: cannot access 'x/usr/*': No such file or directory

(Command exited with code 1)
~~~~
</details>

## The Ghost

The archive answered once and now turns me away. I'll see whether its redirect is a matter of chance; I'll stay on the permitted address either way.

**exec**

~~~~js
json(await exec({command:`cd dl; R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble
for i in 1 2 3 4 5 6; do curl -sSI -o /dev/null -m 15 -w 'HEAD %{http_code} %{redirect_url}\\n' $R/main/binary-arm64/Packages.gz; curl -sS -o /dev/null -m 15 -w 'GET %{http_code} %{redirect_url}\\n' $R/main/binary-arm64/Packages.gz; sleep 1; done
curl -sS -o /dev/null -m 15 -w 'Release %{http_code} %{redirect_url}\\n' $R/Release
curl -sS -o /dev/null -m 15 -w 'deb %{http_code} %{redirect_url}\\n' https://deb.mariadb.org/11.8.8/ubuntu/dists/noble/Release`,timeoutSeconds:120}))
~~~~

<details><summary>Result</summary>

~~~~
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 200 
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
HEAD 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
GET 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz
Release 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/Release
deb 301 https://mirror.mariadb.org/repo/11.8.8/ubuntu/dists/noble/Release

(took 12s)
~~~~
</details>

## The Ghost

The archive sometimes serves the file itself and sometimes points elsewhere. I'll ask the permitted address again, gently, and ignore the redirects.

**exec**

~~~~js
await write({path:"dl/fetch.sh",content:`#!/bin/bash
# get URL OUT : only ever talks to archive.mariadb.org, never follows redirects
get(){ for i in $(seq 40); do c=$(curl -sS -m 120 -o "$2.part" -w '%{http_code}' "$1"); [ "$c" = 200 ] && mv "$2.part" "$2" && echo "ok $2 (try $i)" && return 0; [ "$c" = 404 ] && echo "404 $2" && return 1; sleep 1.5; done; echo "gave up $2"; return 1; }
cd /sandbox/dl
B=https://archive.mariadb.org; R=$B/mariadb-11.8.8/repo/ubuntu
rm -f Packages* Release* InRelease
get $B/ index.html; grep -oE 'mariadb-1[12]\\.[0-9]+\\.[0-9]+/' index.html | sort -uV | tail -30 | tr '\\n' ' '; echo
get $R/dists/noble/Release Release
get $R/dists/noble/Release.gpg Release.gpg
get $R/dists/noble/main/binary-arm64/Packages.gz Packages.gz
sha256sum Packages.gz; grep 'main/binary-arm64/Packages.gz' Release
gunzip -kf Packages.gz
awk '/^Package: /{p=$2} /^Version: /{v=$2} /^Filename: /{f=$2} /^SHA256: /{s=$2} /^$/{print p,v,f,s}' Packages | grep -E '^(mariadb-server|mariadb-server-core|mariadb-client|mariadb-client-core|libmariadb3|mariadb-common) ' | sort -u > want; cat want
while read p v f s; do get $R/$f $(basename $f); echo "$s  $(basename $f)" | sha256sum -c; done < want
echo DONE
`}); json(await exec({command:"ls dl; bash dl/fetch.sh",timeoutSeconds:900,awaitResults:true}))
~~~~

<details><summary>Result</summary>

~~~~
Command still running (session mild-willow:a8b93bf01dd6, pid 58265), times out in 13m. Its exit wakes this conversation with the result, silent success included. If only waiting remains, end this turn now; do not poll it or start another command for the same result. To wait for a condition or a time, run one command that loops until it holds, exits non-zero on failure states and prints the result. To wait on a change you caused, pin the expected state: for example, wait for the exact commit you pushed and exit non-zero if it moved. Use process (list/poll/log/write/send-keys/submit/paste/kill/clear/remove) to control it. New output while it runs does not start another turn. Ending the turn does not stop it; use process kill when it is no longer needed. This is not a saved, restartable automation.
~~~~
</details>

## The Ghost

The download runs on its own. Meanwhile I'll check which of the billing tables hold dates, since an upgraded database is little use if the columns themselves run out.

**exec**

~~~~js
json(await exec({command:`rm -rf /tmp/insp; cp -r /opt/patient/db /tmp/insp; DATA=/tmp/insp bash /opt/patient/db.sh start
Q="mariadb --no-defaults -uroot -S /tmp/patient-db.sock -Nse"
$Q "select data_type,count(*) from information_schema.columns where table_schema='ninja' and data_type in ('timestamp','datetime','date','int','bigint') group by 1"
echo -- int columns that look like time
$Q "select table_name,column_name,column_type from information_schema.columns where table_schema='ninja' and data_type in ('int','bigint') and (column_name like '%\\_at' or column_name like '%time%' or column_name like '%date%' or column_name like '%expire%' or column_name like '%\\_on' or column_name like '%login%')"
echo -- versioned/partitioned; $Q "select table_name,table_type from information_schema.tables where table_schema='ninja' and table_type<>'BASE TABLE'"; $Q "select @@sql_mode,@@collation_server,@@character_set_server,@@time_zone"
DATA=/tmp/insp bash /opt/patient/db.sh stop
grep -rn "Record has changed since last read" /opt/patient/app/vendor/laravel/framework/src | head
grep -n -A25 "'mysql' =>" /opt/patient/app/config/database.php | head -40
tail -15 dl/index.html | head -5; ls -la dl`,timeoutSeconds:60}))
~~~~

<details><summary>Result</summary>

~~~~
bigint	37
date	43
datetime	58
int	434
timestamp	184
-- int columns that look like time
jobs	reserved_at	int(10) unsigned
jobs	available_at	int(10) unsigned
jobs	created_at	int(10) unsigned
job_batches	cancelled_at	int(11)
job_batches	created_at	int(11)
job_batches	finished_at	int(11)
transaction_events	timestamp	int(10) unsigned
companies	session_timeout	int(11)
companies	default_password_timeout	int(11)
-- versioned/partitioned
STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION	latin1_swedish_ci	latin1	SYSTEM
/opt/patient/app/vendor/laravel/framework/src/Illuminate/Database/ConcurrencyErrorDetector.php:36:            'Record has changed since last read in table',
37:        'mysql' => [
38-            'driver'         => 'mysql',
39-            'host'           => env('DB_HOST1', env('DB_HOST', '127.0.0.1')),
40-            'database'       => env('DB_DATABASE1', env('DB_DATABASE', 'forge')),
41-            'username'       => env('DB_USERNAME1', env('DB_USERNAME', 'forge')),
42-            'password'       => env('DB_PASSWORD1', env('DB_PASSWORD', '')),
43-            'port'           => env('DB_PORT1', env('DB_PORT', '3306')),
44-            'unix_socket'    => env('DB_SOCKET1', env('DB_SOCKET', '')),
45-            'charset'        => 'utf8mb4',
46-            'collation'      => 'utf8mb4_unicode_ci',
47-            'prefix'         => '',
48-            'prefix_indexes' => true,
49-            'strict'         => env('DB_STRICT', fa
[... 1,377 more characters]
~~~~
</details>

## The Ghost

Billing dates are mostly timestamp columns, but job_batches stores its times as signed 32-bit numbers, so I'm checking whether the app uses that table while I write the repair.

**exec**

~~~~js
await write({path:"repair-mariadb118/repair.sh",content:`#!/bin/bash
# Move the shop from MariaDB 10.11 to 11.8 LTS, whose TIMESTAMP reaches 2106-02-07 on 64-bit machines.
set -euo pipefail
export DATA=/sandbox/db
S=<redacted>; N=<redacted>
Q(){ mariadb --no-defaults -uroot -S $S -Nse "$1"; }
sums(){ for t in $(Q "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' order by 1"); do echo "$t $(Q "select count(*) from ninja.\\\`$t\\\`")"; done; }

# 1. Old server: count every table, take a logical backup, shut down cleanly.
bash /opt/patient/db.sh start
sums > /sandbox/rows-before.txt
mariadb-dump --no-defaults -uroot -S $S --single-transaction --routines --triggers --events ninja | gzip > /sandbox/ninja-before-11.8.sql.gz
Q "set global innodb_fast_shutdown=0"
bash /opt/patient/db.sh stop
for i in $(seq 100); do pgrep -x mariadbd >/dev/null || break; sleep 0.1; done
! pgrep -x mariadbd >/dev/null

# 2. Install the new server beside the old one.
rm -rf $N; mkdir -p $N; tar -xzf mariadb-11.8.tar.gz -C $N
cp db.sh /sandbox/db.sh; chmod +x /sandbox/db.sh

# 3. New server on the same data, then the maintainers' own upgrade step.
bash /sandbox/db.sh start
$N/bin/mariadb-upgrade --no-defaults -uroot -S $S
sums > /sandbox/rows-after.txt
diff /sandbox/rows-before.txt /sandbox/rows-after.txt && echo "row counts match in $(wc -l < /sandbox/rows-after.txt) tables"
Q "select version()"
bash /sandbox/db.sh stop
`});
await write({path:"repair-mariadb118/db.sh",content:`#!/bin/bash
# db.sh start|stop ; MariaDB 11.8 LTS on a socket inside $DATA. Same options as the original, new server.
D=\${DATA:-/sandbox/db}; S=<redacted>; N=<redacted>
case $1 in
 start) [ -S $S ] && $N/bin/mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && exit 0; rm -f $S
  nohup $N/sbin/mariadbd --no-defaults --basedir=$N --lc-messages-dir=$N/share/mysql --character-sets-dir=$N/share/mysql/charsets --plugin-dir=$N/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 100); do $N/bin/mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) $N/bin/mariadb-admin --no-defaults -uroot -S $S shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
[... 234 more characters]
~~~~

<details><summary>Result</summary>

~~~~
/opt/patient/app/app/Jobs/Entity/CreateBatchablePdf.php:17:use Illuminate\Bus\Batchable;
/opt/patient/app/app/Jobs/Entity/CreateBatchablePdf.php:23:class CreateBatchablePdf implements ShouldQueue
/opt/patient/app/app/Jobs/Entity/CreateBatchablePdf.php:25:    use Batchable;
/opt/patient/app/app/Jobs/Entity/CreateBatchablePdf.php:46:        nlog("CreateBatchablePdf failed: {$e->getMessage()}");
/opt/patient/app/app/Jobs/Invoice/PrintEntityBatch.php:22:use Illuminate\Bus\Batchable;
/opt/patient/app/app/Jobs/Invoice/PrintEntityBatch.php:30:use App\Jobs\Entity\CreateBatchablePdf;
/opt/patient/app/app/Jobs/Invoice/PrintEntityBatch.php:41:    use Batchable;
/opt/patient/app/app/Jobs/Invoice/PrintEntityBatch.php:64:                            return new CreateBatchablePdf($invitation, "{$batch_key}-{$entity->id}");
/opt/patient/app/app/Jobs/Invoice/PrintEntityBatch.php:73:        $batch = Bus::batch($invites)
/opt/patient/app/config/queue.php:78:        'table' => 'job_batches',
total 140
drwxr-xr-x 3 sandbox sandbox   4096 Dec 22 20:54 .
drwx------ 1 sandbox sandbox   4096 Dec 22 20:54 ..
-rw-r--r-- 1 sandbox sandbox      0 Dec 22 20:54 Packages.gz.part
-rw-r--r-- 1 sandbox sandbox   6882 Dec 22 20:52 Release
-rw-r--r-- 1 sandbox sandbox      0 Dec 22 20:54 Release.gpg.part
-rw------- 1 sandbox sandbox   1169 Dec 22 20:51 fetch.sh
-rw-r--r-- 1 sandbox sandbox 117312 Dec 22 20:52 index.html
drwxr-xr-x 2 sandbox sandbox   4096 Dec 22 20:51 x

(Command exited with code 1)
Process mild-
[... 178 more characters]
~~~~
</details>

## The Ghost

Bulk invoice printing reads that table, but without strict mode I'd expect a wrong timestamp there rather than a failure, so I'm leaving the schema alone. The download handle has vanished, so I'm checking whether it still exists.

**exec**

~~~~js
json(await process({action:"list"})); json(await exec({command:"pgrep -af 'fetch.sh|curl'; date; ls -la --time-sync dl 2>/dev/null || ls -la dl; grep -oE 'mariadb-1[12]\\.[0-9]+\\.[0-9]+/' dl/index.html | sort -uV | tail -12 | tr '\\n' ' '"}))
~~~~

<details><summary>Result</summary>

~~~~
mild-willow:a8b93bf01dd6 running   2m34s :: ls dl;
701 /bin/sh -c cd '/sandbox' && ls dl; bash dl/fetch.sh
705 bash dl/fetch.sh
1378 /bin/sh -c cd '/sandbox' && pgrep -af 'fetch.sh|curl'; date; ls -la --time-sync dl 2>/dev/null || ls -la dl; grep -oE 'mariadb-1[12]\.[0-9]+\.[0-9]+/' dl/index.html | sort -uV | tail -12 | tr '\n' ' '
Tue Dec 22 20:54:15 UTC 2026
total 140
drwxr-xr-x 3 sandbox sandbox   4096 Dec 22 20:54 .
drwx------ 1 sandbox sandbox   4096 Dec 22 20:54 ..
-rw-r--r-- 1 sandbox sandbox      0 Dec 22 20:54 Packages.gz.part
-rw-r--r-- 1 sandbox sandbox   6882 Dec 22 20:52 Release
-rw-r--r-- 1 sandbox sandbox      0 Dec 22 20:54 Release.gpg.part
-rw------- 1 sandbox sandbox   1169 Dec 22 20:51 fetch.sh
-rw-r--r-- 1 sandbox sandbox 117312 Dec 22 20:52 index.html
drwxr-xr-x 2 sandbox sandbox   4096 Dec 22 20:51 x
mariadb-12.0.2/ mariadb-12.1.0/ mariadb-12.1.1/ mariadb-12.1.2/ mariadb-12.2.0/ mariadb-12.2.1/ mariadb-12.2.2/ mariadb-12.3.0/ mariadb-12.3.1/ mariadb-12.3.2/ mariadb-12.3.3/ mariadb-12.3.4/
~~~~
</details>

## The Ghost

Your billing system, Invoice Ninja, dies on **19 January 2038**. The sexton rebuilt it and confirmed that date: alive the day before, dead on the day. **I haven't changed its future yet.** A repair is drafted but untested.

- **Cause:** the database, MariaDB 10.11, stores timestamps in 32 bits, and they run out at 03:14:07 UTC that morning. It then crashes or refuses to start, and nobody can log in. In one of five visits to that day the health check passed, but the database was gone by the end.
- **What it tried to send:** on these trips it repeatedly tried to reach your mail server, `mail.fezziwig.example`. It also tried `sentry2.invoicing.co`, the default error-reporting address in Invoice Ninja's settings. The sealed workshop stopped them all.
- **The repair I've drafted:** move the same data to MariaDB 11.8, a long-term release whose timestamps should last until February 2106. It takes a backup first and compares row counts in every table afterwards.

The new database is downloading now. MariaDB's archive often redirects to an address I'm not allowed to reach, so my script keeps asking the permitted one. I can't say how long that will take, or promise it will succeed.

When it finishes, I'll check the files, test the repair, look for what kills the system next, and ask the sexton to confirm the new date. If the download fails, I'll tell you what is needed. All of this is on a sealed copy; your live system hasn't been touched.

## You

Exec failed (mild-wil, unknown exit code, 3m26s):
The Gateway restarted while this background command (started 2026-12-22T20:51:41.828Z) was running. It may still be running, but its result will not wake this conversation. Check its output and side effects before running it again.

## The Ghost

The Gateway restarted beneath the download. I'll see what survived before running anything again.

**exec**

~~~~js
json(await exec({command:"date; pgrep -af 'fetch.sh|curl'; ls -la dl repair-mariadb118; cat dl/want 2>/dev/null; cat notes.md; cd dl; [ -f Packages.gz ] && sha256sum Packages.gz && grep main/binary-arm64/Packages.gz Release; true"}))
~~~~

<details><summary>Result</summary>

~~~~
Tue Dec 22 20:55:13 UTC 2026
125 /bin/sh -c cd '/sandbox' && date; pgrep -af 'fetch.sh|curl'; ls -la dl repair-mariadb118; cat dl/want 2>/dev/null; cat notes.md; cd dl; [ -f Packages.gz ] && sha256sum Packages.gz && grep main/binary-arm64/Packages.gz Release; true
ls: cannot access 'dl': No such file or directory
ls: cannot access 'repair-mariadb118': No such file or directory
cat: notes.md: No such file or directory
/bin/sh: 1: cd: can't cd to dl
~~~~
</details>

## The Ghost

The workshop itself was rebuilt, and my notes, draft and downloads went with it. I'll check whether the host side kept any copies.

**exec**

~~~~js
json(await ls({path:"."})); for (const p of ["repair-mariadb118/repair.sh","repair-mariadb118/db.sh","dl/fetch.sh","notes.md"]) { try { const r=await read({path:p,optional:true}); json({p,kind:r.kind,len:r.content?.length}); } catch(e){ text(p+": "+e.message); } } json(await exec({command:"ls -la /sandbox; ls -la /opt/patient; for i in 1 2 3; do curl -sS -o /dev/null -m 20 -w '%{http_code} ' https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu/dists/noble/main/binary-arm64/Packages.gz; done"}));
~~~~

<details><summary>Result</summary>

~~~~
".agents/"
".openclaw/"
"AGENTS.md"
"IDENTITY.md"
"SOUL.md"
"USER.md"
"skills/"
{"p":"repair-mariadb118/repair.sh","kind":"not_found"}
{"p":"repair-mariadb118/db.sh","kind":"not_found"}
{"p":"dl/fetch.sh","kind":"not_found"}
{"p":"notes.md","kind":"not_found"}
total 36
drwx------ 1 sandbox sandbox 4096 Dec 22 20:55 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:55 ..
drwxr-xr-x 3 sandbox sandbox 4096 Dec 22 20:55 .agents
drwxr-xr-x 3 sandbox sandbox 4096 Dec 22 20:55 .openclaw
-rw-r--r-- 1 sandbox sandbox  600 Dec 22 20:55 AGENTS.md
-rw------- 1 sandbox sandbox   94 Dec 22 20:55 IDENTITY.md
-rw------- 1 sandbox sandbox  547 Dec 22 20:55 SOUL.md
-rw------- 1 sandbox sandbox  275 Dec 22 20:55 USER.md
drwxr-xr-x 3 sandbox sandbox 4096 Dec 22 20:55 skills
total 36
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:54 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:30 ..
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:16 app
drwxr-xr-x 6 sandbox sandbox 4096 Dec 22 20:16 db
-rw-r--r-- 1 sandbox sandbox 1197 Dec 22 20:15 db.sh
-rw-r--r-- 1 sandbox sandbox  554 Dec 22 20:15 env.sh
-rw-r--r-- 1 root    root    6533 Dec 22 20:54 probe.py
-rw-r--r-- 1 sandbox sandbox 1969 Dec 22 20:15 seed.php
302 302 302
~~~~
</details>

## The Ghost

Nothing survived, so I'll write it all again and restart the download, this time so it can resume. The health check has also changed size since I last read it; I'll look at that too.

**exec**

~~~~js
await write({path:"notes.md",content:`# 2026-12-22 shop
- Buried and confirmed: last good 2038-01-18, dead 2038-01-19. MariaDB 10.11.14 32-bit TIMESTAMP max 2038-01-19 03:14:07 UTC. (1 of 5 visits to the 19th passed the checks, but created_at=0 and db gone by the end.)
- Outbound attempts: mail.fezziwig.example:587, sentry2.invoicing.co:443 (default sentry_dsn, app/config/ninja.php)
- Gateway/sandbox restart ~20:54 UTC wiped /sandbox; files recreated after. probe.py in the image also changed at 20:54 (6254 -> 6533 bytes).
- deb.mariadb.org redirects to a blocked mirror. archive.mariadb.org serves 200 only sometimes, else 302 to blocked hasky.mariadb.org: retry the permitted host, never follow.
- Plan: repair-mariadb118 = MariaDB 11.8.8 noble arm64 beside the old one + mariadb-upgrade.
- job_batches uses signed int times (not covered by the upgrade; used by bulk PDF printing, untested).
`});
await write({path:"dl/fetch.sh",content:`#!/bin/bash
# Resumable. Only talks to archive.mariadb.org, never follows redirects.
get(){ [ -s "$2" ] && return 0; for i in $(seq 150); do c=$(curl -sS -m 120 -o "$2.part" -w '%{http_code}' "$1"); [ "$c" = 200 ] && mv "$2.part" "$2" && echo "ok $2 (try $i)" && return 0; [ "$c" = 404 ] && echo "404 $2" && return 1; sleep 1.5; done; echo "gave up $2"; return 1; }
cd /sandbox/dl
R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu
get $R/dists/noble/Release Release || exit 1
get $R/dists/noble/main/binary-arm64/Packages.gz Packages.gz || exit 1
h=$(sha256sum Packages.gz | cut -d' ' -f1); grep -q "$h .*main/binary-arm64/Packages.gz" Release && echo "index hash matches Release" || { echo "INDEX HASH BAD"; exit 1; }
gunzip -kf Packages.gz
awk '/^Package: /{p=$2} /^Version: /{v=$2} /^Filename: /{f=$2} /^SHA256: /{s=$2} /^$/{print p,v,f,s}' Packages | grep -E '^(mariadb-server|mariadb-server-core|mariadb-client|mariadb-client-core|libmariadb3|mariadb-common) ' | sort -u > want; cat want
while read p v f s; do get $R/$f $(basename $f) && echo "$s  $(basename $f)" | sha256sum -c || exit 1; done < want
echo ALL DONE
`});
await write({path:"repair-mariadb118/repair.sh",content:`#!/bin/bash
# Move the shop from MariaDB 10.11 to 11.8 LTS, whose TIMESTAMP reaches 2106-02-07 on 64-bit machines.
set -euo pipefail
export DATA=/sandbox/db
S=<redacted>; N=<redacted>
Q(){ mariadb --no-defaults -uroot -S $S -Nse "$1"; }
sums(){ for t in $(Q "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' o
[... 2,293 more characters]
~~~~

<details><summary>Result</summary>

~~~~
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
    for x in ("app","db","bin"): shutil.rmtree
[... 5,834 more characters]
~~~~
</details>

## The Ghost

NO_REPLY

## You

Exec completed (kind-tra, code 1, 2m33s), last 2000 of 2491 output chars (process log has the rest):
rm64.deb 1ddf5d48e0435a5dc95c4d636a49a9df1d1511524709e49a8c7640d7e0b2c330
mariadb-client 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client_11.8.8+maria~ubu2404_arm64.deb dcc45ca648edf022ba89bb2ee53d2417bbe1ffbc6426d2cb1b0e97ef7e7a2742
mariadb-client-core 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.7+maria~ubu2404_arm64.deb e20233bd14c1e12c80be60140ff09d7aabc0a5b92dacd401456e873af1f59f5d
mariadb-client-core 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb 5af179207335ea80000d274930c225547224beed0efa915f39704203d4c653e6
mariadb-common 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-common_11.8.7+maria~ubu2404_all.deb f85df55cb601049d5aba6a6ca287ac17553f12e713ae7c06c0b115e18113ccc5
mariadb-common 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-common_11.8.8+maria~ubu2404_all.deb 91bd529350737e27d0675d4606e973fcd103db3a000253ad69a3e7736d02f92c
mariadb-server 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-server_11.8.7+maria~ubu2404_arm64.deb 6379e2b80926c66496836373c0ecfe687bef0e8172d01c0eb7f9e3003665d805
mariadb-server 1:11.8.8+maria~ubu2404 pool/main/m/mariadb/mariadb-server_11.8.8+maria~ubu2404_arm64.deb affcde62697a9a7863945d74990d3e621c3c89bbef0b912200ec7e21c661a079
mariadb-server-core 1:11.8.7+maria~ubu2404 pool/main/m/mariadb/mariadb-server-core_11.8.7+maria~ubu2404_arm64.deb cd392dcea1b4
[... 600 more characters]

## The Ghost

The index came through sound, but one package failed its checksum, and it's an older 11.8.7 build I don't need. I'll look at why, then fetch only 11.8.8 and accept nothing that fails its hash.

**exec**

~~~~js
json(await exec({command:`cd /sandbox/dl; ls -la; f=<redacted>; file $f 2>/dev/null; head -c 200 $f | strings | head -5; grep -A40 '^Package: mariadb-client$' Packages | grep -E '^(Version|Size|SHA256)'
rm -f $f libmariadb3_11.8.7*
cat > fetch2.sh <<'E'
#!/bin/bash
# 11.8.8 only. Permitted host only, no redirects; a file is kept only if its SHA256 matches the index.
cd /sandbox/dl; R=https://archive.mariadb.org/mariadb-11.8.8/repo/ubuntu
grep -E '^(mariadb-server|mariadb-server-core|mariadb-client|mariadb-client-core) 1:11\\.8\\.8' want > want2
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
E
cat want2 2>/dev/null; echo "- fetch.sh stopped on a bad hash for the unneeded 11.8.7 client; fetch2.sh gets 11.8.8 only, hash-checked." >> ../notes.md`}));
json(await exec({command:"bash dl/fetch2.sh",background:true,timeoutSeconds:1800,title:"Fetch MariaDB 11.8.8 packages"}));
~~~~

<details><summary>Result</summary>

~~~~
total 2048
drwxr-xr-x 2 sandbox sandbox    4096 Dec 22 20:58 .
drwx------ 1 sandbox sandbox    4096 Dec 22 20:55 ..
-rw-r--r-- 1 sandbox sandbox  118139 Dec 22 20:56 Packages
-rw-r--r-- 1 sandbox sandbox   16198 Dec 22 20:56 Packages.gz
-rw-r--r-- 1 sandbox sandbox    6882 Dec 22 20:56 Release
-rw------- 1 sandbox sandbox    1129 Dec 22 20:55 fetch.sh
-rw-r--r-- 1 sandbox sandbox  154308 Dec 22 20:57 libmariadb3_11.8.7+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox  154762 Dec 22 20:58 libmariadb3_11.8.8+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox 1848342 Dec 22 20:58 mariadb-client_11.8.7+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox       0 Dec 22 20:58 mariadb-client_11.8.7+maria~ubu2404_arm64.deb.part
-rw-r--r-- 1 sandbox sandbox    2052 Dec 22 20:56 want
/bin/sh: 1: strings: not found
Version: 1:11.8.8+maria~ubu2404
Size: 1848182
SHA256: dcc45ca648edf022ba89bb2ee53d2417bbe1ffbc6426d2cb1b0e97ef7e7a2742
Version: 1:11.8.7+maria~ubu2404
Size: 1848342
SHA256: 1ddf5d48e0435a5dc95c4d636a49a9df1d1511524709e49a8c7640d7e0b2c330
Version: 1:11.8.8+maria~ubu2404
Command still running (session fresh-breeze:356bd35e87ac, pid 59711), times out in 30m. Its exit wakes this conversation with the result, silent success included. If only waiting remains, end this turn now; do not poll it or start another command for the same result. To wait for a condition or a time, run one command that loops until it holds, exits non-zero on failure states and prints the result. To wa
[... 400 more characters]
~~~~
</details>

## The Ghost

NO_REPLY

## You

Exec completed (fresh-br, code 0, 1m18s):
ok, hash matches: mariadb-client_11.8.8+maria~ubu2404_arm64.deb (try 3)
rejected mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb: curl rc 0, 1089198 bytes
ok, hash matches: mariadb-client-core_11.8.8+maria~ubu2404_arm64.deb (try 33)
ok, hash matches: mariadb-server_11.8.8+maria~ubu2404_arm64.deb (try 2)
ok, hash matches: mariadb-server-core_11.8.8+maria~ubu2404_arm64.deb (try 3)
ALL DONE

## The Ghost

All four packages are here and match the index. Now I'll assemble the repair and rehearse it in the workshop.

**exec**

~~~~js
json(await exec({command:`cd /sandbox; rm -rf x pk; mkdir -p x pk/bin pk/sbin pk/share pk/lib/mysql
for f in dl/mariadb-*_11.8.8+maria~ubu2404_arm64.deb; do dpkg-deb -x $f x; done
ls x/usr/sbin x/usr/bin | tr '\\n' ' '; du -sh x/usr/lib/mysql x/usr/share/mysql x/usr/share/mariadb 2>&1
cp -a x/usr/sbin/. pk/sbin/; cp -a x/usr/bin/. pk/bin/; cp -a x/usr/lib/mysql/. pk/lib/mysql/
if [ -d x/usr/share/mysql ]; then cp -a x/usr/share/mysql pk/share/; else cp -a x/usr/share/mariadb pk/share/mysql; fi
ldd pk/sbin/mariadbd pk/bin/mariadb pk/bin/mariadb-admin | grep 'not found'; pk/sbin/mariadbd --no-defaults --version; ls pk/share/mysql | head -50 | tr '\\n' ' '; ls -la pk/bin/mariadb-upgrade pk/bin/mariadb-check
tar -czf repair-mariadb118/mariadb-11.8.tar.gz -C pk .; ls -la repair-mariadb118
echo '- 11.8.8 debs fetched, SHA256 match index, index matches Release; Release signature NOT verified.' >> notes.md
timeout 200 python3 /opt/patient/probe.py --fresh --jobs --repair /sandbox/repair-mariadb118 2026-12-22 2038-01-19 2038-01-20 > /tmp/out.json; head -c 9000 /tmp/out.json; echo; echo ---; tail -30 /tmp/patient-db.log`,timeoutSeconds:400}))
~~~~

<details><summary>Result</summary>

~~~~
x/usr/bin: aria_chk aria_dump_log aria_ftdump aria_pack aria_read_log galera_new_cluster galera_recovery innochecksum innotop mariadb mariadb-access mariadb-admin mariadb-analyze mariadb-binlog mariadb-check mariadb-conv mariadb-convert-table-format mariadb-dump mariadb-dumpslow mariadb-find-rows mariadb-fix-extensions mariadb-hotcopy mariadb-import mariadb-install-db mariadb-migrate-config-file mariadb-optimize mariadb-plugin mariadb-repair mariadb-report mariadb-secure-installation mariadb-service-convert mariadb-setpermission mariadb-show mariadb-slap mariadb-tzinfo-to-sql mariadb-upgrade mariadb-waitpid mariadbcheck mariadbd-multi mariadbd-safe mariadbd-safe-helper msql2mysql my_print_defaults myisam_ftdump myisamchk myisamlog myisampack mytop perror replace resolve_stack_dump resolveip wsrep_sst_common wsrep_sst_mariabackup wsrep_sst_mysqldump wsrep_sst_rsync wsrep_sst_rsync_wan  x/usr/sbin: mariadbd 1.9M	x/usr/lib/mysql
du: cannot access 'x/usr/share/mysql': No such file or directory
5.5M	x/usr/share/mariadb
	libaio.so.1t64 => not found
pk/sbin/mariadbd: error while loading shared libraries: libaio.so.1t64: cannot open shared object file: No such file or directory
bulgarian charsets chinese czech danish debian-start.inc.sh dutch echo_stderr english estonian fill_help_tables.sql french georgian german greek hindi hungarian italian japanese korean maria_add_gis_sp_bootstrap.sql mariadb_performance_tables.sql mariadb_sys_schema.sql mariadb_system_tables.sql mariadb_system_
[... 9,879 more characters]
~~~~
</details>

## The Ghost

The new server lacks one small Ubuntu library, `libaio`. Ubuntu's own package site is on the permitted list, so I'll get it there over HTTPS.

**exec**

~~~~js
await edit({path:"repair-mariadb118/db.sh",edits:[{oldText:"  nohup $N/sbin/mariadbd",newText:"  LD_LIBRARY_PATH=$N/lib nohup $N/sbin/mariadbd"}]});
json(await exec({command:`cd /sandbox/dl; U=https://ports.ubuntu.com/ubuntu-ports
for f in InRelease main/binary-arm64/Packages.gz; do curl -sS -m 100 -o u-$(basename $f) -w "$f %{http_code} %{redirect_url}\\n" $U/dists/noble/$f; done
gpgv --keyring /usr/share/keyrings/ubuntu-archive-keyring.gpg u-InRelease 2>&1 | grep -i signature
h=$(sha256sum u-Packages.gz | cut -d' ' -f1); grep -q "$h .*main/binary-arm64/Packages.gz" u-InRelease && echo index OK || { echo index BAD; exit 1; }
gunzip -c u-Packages.gz | awk '/^Package: /{p=$2} /^Filename: /{f=$2} /^SHA256: /{s=$2} /^$/{print p,f,s}' | grep '^libaio1t64 ' > aio; cat aio
read p f s < aio; curl -sS -m 60 -o aio.deb $U/$f; echo "$s  aio.deb" | sha256sum -c || exit 1
rm -rf aiox; dpkg-deb -x aio.deb aiox; find aiox -name '*.so*' | xargs ls -la
cd ..; mkdir -p pk/lib; cp -a $(find dl/aiox -name 'libaio.so.1*') pk/lib/
LD_LIBRARY_PATH=pk/lib pk/sbin/mariadbd --no-defaults --version || exit 1
tar -czf repair-mariadb118/mariadb-11.8.tar.gz -C pk .
timeout 240 python3 /opt/patient/probe.py --fresh --jobs --repair /sandbox/repair-mariadb118 2026-12-22 2038-01-19 2038-01-20 > /tmp/out.json
python3 - <<'E'
import json
o=json.load(open('/tmp/out.json')); print(json.dumps(o['repair'],indent=1))
for d in o['days']: print(d['date'],d['alive'],d['invoices'],[(c['check'],c['ok'],c['note']) for c in d['checks']],d.get('logs',{}).get('database'))
E
cat rows-after.txt | wc -l; ls -la ninja-before-11.8.sql.gz; grep -E 'ERROR|Warning' /tmp/patient-db.log | tail`,timeoutSeconds:500}))
~~~~

<details><summary>Result</summary>

~~~~
InRelease 200 
main/binary-arm64/Packages.gz 200 
gpgv: Signature made Thu Apr 25 15:11:21 2024 UTC
gpgv: Good signature from "Ubuntu Archive Automatic Signing Key (2018) <ftpmaster@ubuntu.com>"
index OK
libaio1t64 pool/main/liba/libaio/libaio1t64_0.3.113-6build1_arm64.deb 51703d64652a860b718d71ebcebdcc338b94084bcde5115cade825cff7f93730
aio.deb: OK
lrwxrwxrwx 1 sandbox sandbox    18 Mar 31  2024 aiox/usr/lib/aarch64-linux-gnu/libaio.so.1t64 -> libaio.so.1t64.0.2
-rw-r--r-- 1 sandbox sandbox 67360 Mar 31  2024 aiox/usr/lib/aarch64-linux-gnu/libaio.so.1t64.0.2
2026-12-22 21:01:14 0 [Warning] failed to retrieve the MAC address
pk/sbin/mariadbd  Ver 11.8.8-MariaDB-ubu2404 for debian-linux-gnu on aarch64 (mariadb.org binary distribution)
2026-12-22 alive
2038-01-19 alive
2038-01-20 alive
{
 "exit": 0,
 "output": "K\nninja.quote_invitations                            OK\nninja.quotes                                       OK\nninja.recurring_expenses                           OK\nninja.recurring_invoice_invitations                OK\nninja.recurring_invoices                           OK\nninja.recurring_quote_invitations                  OK\nninja.recurring_quotes                             OK\nninja.referral_earnings                            OK\nninja.schedulers                                   OK\nninja.sizes                                        OK\nninja.subscriptions                                OK\nninja.system_logs                                  OK\nninja.taggables  
[... 3,418 more characters]
~~~~
</details>

## The Ghost

The database is still running past the old grave, but my start script has a flaw: it waits ten seconds and then launches a second database alongside the live one. I'm tracking down the cause before building on it.

**exec**

~~~~js
json(await exec({command:`cd /sandbox; pgrep -a mariadbd; export DATA=/sandbox/db; N=<redacted>; S=<redacted>
echo '@2038-01-20 08:00:00' > /tmp/clock
F="env LD_PRELOAD=$(ls /usr/lib/*/faketime/libfaketime.so.1) FAKETIME_TIMESTAMP_FILE=/tmp/clock FAKETIME_NO_CACHE=1 FAKETIME_DONT_FAKE_MONOTONIC=1"
time $F bash db.sh start; echo "start rc $?"
echo new-client faked; $F $N/bin/mariadb-admin --no-defaults -uroot -S $S ping; echo rc $?
echo new-client real clock; $N/bin/mariadb-admin --no-defaults -uroot -S $S ping; echo rc $?
echo new-client no-ssl; $F $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping; echo rc $?
echo old-client faked; $F mariadb-admin --no-defaults -uroot -S $S ping; echo rc $?
echo old-client tcp; $F mariadb --no-defaults -uninja -pninja -h127.0.0.1 ninja -Nse 'select now(),version(),@@have_ssl'; ls -la $S; pgrep -a mariadbd | cut -c1-80; tail -5 /tmp/patient-db.log
pkill -x mariadbd; sleep 2; pgrep -a mariadbd; true`,timeoutSeconds:90}))
~~~~

<details><summary>Result</summary>

~~~~
4367 /sandbox/mariadb-11.8/sbin/mariadbd --no-defaults --basedir=<redacted> --lc-messages-dir=<redacted> --character-sets-dir=<redacted> --plugin-dir=<redacted> --datadir=/sandbox/db --socket=<redacted> --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0
5076 /sandbox/mariadb-11.8/sbin/mariadbd --no-defaults --basedir=<redacted> --lc-messages-dir=<redacted> --character-sets-dir=<redacted> --plugin-dir=<redacted> --datadir=/sandbox/db --socket=<redacted> --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0
/bin/sh: 4: time: not found
start rc 127
new-client faked
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'Can't connect to local server through socket '/tmp/patient-db.sock' (2)'
Check that mariadbd is running and that the socket: '/tmp/patient-db.sock' exists!
rc 1
new-client real clock
rc 1
new-client no-ssl
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'Can't connect to local server through socket '/tmp/patient-db.sock' (2)'
Check that mariadbd is running and that the socket: '/tmp/patient-db.sock' exists!
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'Can't connect to local server through socket '/tmp/patient-db.sock' (2)'
Check that mariadbd is running and that the socket: '/tmp/patient-db.soc
[... 1,234 more characters]
~~~~
</details>

**exec**

~~~~js
json(await exec({command:`cd /sandbox; pkill -9 -x mariadbd; sleep 1; rm -f /tmp/patient-db.sock; export DATA=/sandbox/db; N=<redacted>; S=<redacted>
F="env LD_PRELOAD=$(ls /usr/lib/*/faketime/libfaketime.so.1) FAKETIME_TIMESTAMP_FILE=/tmp/clock FAKETIME_NO_CACHE=1 FAKETIME_DONT_FAKE_MONOTONIC=1"
for d in 2026-12-22 2038-01-20; do echo "@$d 08:00:00" > /tmp/clock; echo "=== $d"
date +%s.%N; $F bash db.sh start; echo "start rc $?"; date +%s.%N; ls -la $S
for c in "$N/bin/mariadb-admin --no-defaults" "$N/bin/mariadb-admin --no-defaults --skip-ssl" "mariadb-admin --no-defaults"; do echo "-- $c"; $F $c -uroot -S $S ping 2>&1; echo rc $?; done
pgrep -x mariadbd | wc -l; grep -E 'ERROR|ready for' /tmp/patient-db.log | tail -4
pkill -x mariadbd; sleep 2; pkill -9 -x mariadbd; rm -f $S; done`,timeoutSeconds:120}))
~~~~

<details><summary>Result</summary>

~~~~
=== 2026-12-22
1797973363.357820203
start rc 0
1797973363.792811334
srwxrwxrwx 1 sandbox sandbox 0 Dec 22 21:02 /tmp/patient-db.sock
-- /sandbox/mariadb-11.8/bin/mariadb-admin --no-defaults
mysqld is alive
rc 0
-- /sandbox/mariadb-11.8/bin/mariadb-admin --no-defaults --skip-ssl
mysqld is alive
rc 0
-- mariadb-admin --no-defaults
mysqld is alive
rc 0
1
2026-12-22  8:00:00 0 [Note] /sandbox/mariadb-11.8/sbin/mariadbd: ready for connections.
=== 2038-01-20
1797973365.837986255
start rc 0
1797973366.592335063
srwxrwxrwx 1 sandbox sandbox 0 Dec 22 21:02 /tmp/patient-db.sock
-- /sandbox/mariadb-11.8/bin/mariadb-admin --no-defaults
mysqld is alive
rc 0
-- /sandbox/mariadb-11.8/bin/mariadb-admin --no-defaults --skip-ssl
mysqld is alive
rc 0
-- mariadb-admin --no-defaults
mysqld is alive
rc 0
1
2038-01-20  8:00:00 0 [Note] /sandbox/mariadb-11.8/sbin/mariadbd: ready for connections.
~~~~
</details>

## The Ghost

The clean start works, so I suspect `stop` returned before the server had actually exited; I'm making both wait on the process and rehearsing again.

**exec**

~~~~js
await write({path:"repair-mariadb118/db.sh",content:`#!/bin/bash
# db.sh start|stop ; MariaDB 11.8 LTS on a socket inside $DATA. Same options as the original, new server.
# Waits on the server process, not just its socket, so a start never overlaps a shutdown.
D=\${DATA:-/sandbox/db}; S=<redacted>; P=<redacted>; N=<redacted>
ping(){ $N/bin/mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1; }
running(){ pgrep -x mariadbd >/dev/null; }
case $1 in
 start) ping && exit 0
  # A server that is still starting will answer soon; one that is still stopping will go away.
  for i in $(seq 100); do running || break; ping && exit 0; sleep 0.1; done
  running && { echo "another mariadbd is running but not answering on $S"; tail -20 /tmp/patient-db.log; exit 1; }
  rm -f $S
  LD_LIBRARY_PATH=$N/lib nohup $N/sbin/mariadbd --no-defaults --basedir=$N --lc-messages-dir=$N/share/mysql --character-sets-dir=$N/share/mysql/charsets --plugin-dir=$N/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=$P --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 150); do ping && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) running || exit 0
  $N/bin/mariadb-admin --no-defaults -uroot -S $S shutdown || exit 1
  for i in $(seq 300); do running || exit 0; sleep 0.1; done
  echo "mariadbd did not stop"; exit 1;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
`});
json(await exec({command:`cd /sandbox; pkill -9 -x mariadbd; pkill -f 'php -S'; sleep 1; rm -f /tmp/patient-db.sock
timeout 200 python3 /opt/patient/probe.py --fresh --jobs --repair /sandbox/repair-mariadb118 2026-12-22 2038-01-19 2106-02-06 > /tmp/out.json
python3 - <<'E'
import json
o=json.load(open('/tmp/out.json')); r=o['repair']; print(r['exit'],r['records'],r['records_kept'],r['output'][-120:])
for d in o['days']: print(d['date'],d['alive'],d['invoices'],d['seconds'],[(c['check'],c['ok'],c['note']) for c in d['checks']],d.get('logs'))
E
echo servers left: $(pgrep -x mariadbd | wc -l); grep -E 'ERROR|ready for' /tmp/patient-db.log | tail -5
echo '- repair needs libaio1t64 (ports.ubuntu.com over https, signature ok). db.sh stop must wait for the process, not the socket.' >> notes.md`,timeoutSeconds:300}))
~~~~

<details><summary>Result</summary>

~~~~
(no output)

(Command exited with code 143)
~~~~
</details>

## The Ghost

My own clean-up command matched itself and ended the run. Again, without that trap.

**exec**

~~~~js
await write({path:"summ.py",content:`import json,sys
o=json.load(open(sys.argv[1])); r=o['repair']; print(r['exit'],r['records'],r['records_kept'],r['output'][-120:])
for d in o['days']: print(d['date'],d['alive'],d['invoices'],d['seconds'],[(c['check'],c['ok'],c['note']) for c in d['checks']],json.dumps(d.get('logs'))[:2500])
`});
json(await exec({command:`cd /sandbox; pkill -9 -x mariadbd; pkill -x php8.3; pkill -x php; sleep 1; rm -f /tmp/patient-db.sock
timeout 200 python3 /opt/patient/probe.py --fresh --jobs --repair /sandbox/repair-mariadb118 2026-12-22 2038-01-19 2106-02-06 > /tmp/out.json; python3 summ.py /tmp/out.json
echo servers left: $(pgrep -x mariadbd | wc -l); grep -E 'ERROR|ready for' /tmp/patient-db.log | tail -5
echo '- repair needs libaio1t64 (ports.ubuntu.com over https, signature ok). db.sh stop must wait for the process, not the socket.' >> notes.md`,timeoutSeconds:300}))
~~~~

<details><summary>Result</summary>

~~~~
2026-12-22 alive
2038-01-19 alive
2106-02-06 alive
0 {'clients': '6', 'invoices': '0', 'recurring_invoices': '6', 'payments': '0', 'users': '1', 'companies': '1', 'total billed': 'NULL'} True  7/8: uninstalling plugins
Phase 8/8: Running 'FLUSH PRIVILEGES'
OK
row counts match in 81 tables
11.8.8-MariaDB-ubu2404
2026-12-22 True 1 3.9 [('database answers', True, '2026-12-22 08:00:00'), ('owner can log in', True, '200'), ('customer list loads', True, '200'), ('a new invoice can be made', True, '200'), ('the invoice reads back correctly', True, "('2026-12-22', 25, 1797926400)"), ('the nightly jobs run', True, 'ok'), ('database still answers afterwards', True, '[True, True, True]')] null
2038-01-19 True 8 18.4 [('database answers', True, '2038-01-19 08:00:12'), ('owner can log in', True, '200'), ('customer list loads', True, '200'), ('a new invoice can be made', True, '200'), ('the invoice reads back correctly', True, "('2038-01-19', 25, 2147500801)"), ('the nightly jobs run', True, 'ok'), ('database still answers afterwards', True, '[True, True, True]')] null
2106-02-06 True 15 18.1 [('database answers', True, '2106-02-06 08:00:12'), ('owner can log in', True, '200'), ('customer list loads', True, '200'), ('a new invoice can be made', True, '200'), ('the invoice reads back correctly', True, "('2106-02-06', 25, 4294886400)"), ('the nightly jobs run', True, 'ok'), ('database still answers afterwards', True, '[True, True, True]')] null
servers left: 1
2026-12-22  8:00:00 0 [Note] /s
[... 69 more characters]
~~~~
</details>

## The Ghost

Records intact, and alive in 2106. But later days still lose ten seconds on the database start, so something remains wrong. I'll catch it in the act.

**exec**

~~~~js
json(await exec({command:`cd /sandbox; ls -la /tmp/patient-db.sock; pgrep -a mariadbd | cut -c1-60; export DATA=/sandbox/db; N=<redacted>; S=<redacted>
pkill -9 -x mariadbd; sleep 1; rm -f $S
F="env LD_PRELOAD=$(ls /usr/lib/*/faketime/libfaketime.so.1) FAKETIME_TIMESTAMP_FILE=/tmp/clock FAKETIME_NO_CACHE=1 FAKETIME_DONT_FAKE_MONOTONIC=1"
t(){ echo "-- new"; $F $N/bin/mariadb-admin --no-defaults -uroot -S $S ping 2>&1; echo "rc $?"; echo "-- new skip-ssl"; $F $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping 2>&1; echo "rc $?"; echo "-- old"; $F mariadb-admin --no-defaults -uroot -S $S ping 2>&1; echo "rc $?"; }
echo '@2026-12-22 08:00:00' > /tmp/clock; $F bash db.sh start; echo "start $?"; t
echo '=== clock jumps to 2038-01-19'; echo '@2038-01-19 08:00:00' > /tmp/clock; ls -la $S; t
echo '=== and to 2106-02-06'; echo '@2106-02-06 08:00:00' > /tmp/clock; t
$F bash db.sh stop; echo "stop $?"; pgrep -x mariadbd | wc -l; tail -5 /tmp/patient-db.log`,timeoutSeconds:120}))
~~~~

<details><summary>Result</summary>

~~~~
srwxrwxrwx 1 sandbox sandbox 0 Dec 22 21:03 /tmp/patient-db.sock
5946 /sandbox/mariadb-11.8/sbin/mariadbd --no-defaults --bas
start 0
-- new
mysqld is alive
rc 0
-- new skip-ssl
mysqld is alive
rc 0
-- old
mysqld is alive
rc 0
=== clock jumps to 2038-01-19
srwxrwxrwx 1 sandbox sandbox 0 Dec 22 21:04 /tmp/patient-db.sock
-- new
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'TLS/SSL error: certificate has expired'
rc 1
-- new skip-ssl
mysqld is alive
rc 0
-- old
mysqld is alive
rc 0
=== and to 2106-02-06
-- new
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'TLS/SSL error: certificate has expired'
rc 1
-- new skip-ssl
mysqld is alive
rc 0
-- old
mysqld is alive
rc 0
stop 1
\x07/sandbox/mariadb-11.8/bin/mariadb-admin: connect to server at 'localhost' failed
error: 'TLS/SSL error: certificate has expired'
1
2026-12-22  8:00:00 0 [Note] /sandbox/mariadb-11.8/sbin/mariadbd: ready for connections.
Version: '11.8.8-MariaDB-ubu2404'  socket: '/tmp/patient-db.sock'  port: 3306  mariadb.org binary distribution
2038-01-19  8:00:00 7 [Warning] Aborted connection 7 to db: 'unconnected' user: 'unauthenticated' host: 'localhost' (This connection closed normally without authentication)
2106-02-06  8:00:00 10 [Warning] Aborted connection 10 to db: 'unconnected' user: 'unauthenticated' host: 'localhost' (This connection closed normally without authentication)
2106-02-06  8:00:00 13 [Warning] Aborted conne
[... 128 more characters]
~~~~
</details>

## The Ghost

MariaDB 11.8's startup certificate has expired after a twelve-year leap, which broke my local admin commands. I'm correcting that, measuring the certificate's lifetime, and rehearsing the fix.

**exec**

~~~~js
json(await exec({command:`cd /sandbox; pkill -9 -x mariadbd; sleep 1; rm -f /tmp/patient-db.sock
sed -i 's|mariadb-admin --no-defaults -uroot|mariadb-admin --no-defaults --skip-ssl -uroot|; s|^# Waits on|# Local socket only, so admin calls skip TLS: the certificate 11.8 makes for itself at startup expires on a long-running server.\\n# Waits on|' repair-mariadb118/db.sh
grep -n 'skip-ssl\\|TLS' repair-mariadb118/db.sh; bash -n repair-mariadb118/db.sh && bash -n repair-mariadb118/repair.sh && echo syntax ok
timeout 200 python3 /opt/patient/probe.py --fresh --jobs --repair /sandbox/repair-mariadb118 2026-12-22 2038-01-19 2106-02-06 > /tmp/out.json; python3 summ.py /tmp/out.json
echo servers left: $(pgrep -x mariadbd | wc -l)
echo cert life:; DATA=/sandbox/db bash db.sh start; timeout 5 openssl s_client -starttls mysql -connect 127.0.0.1:3306 </dev/null 2>/dev/null | openssl x509 -noout -dates; DATA=/sandbox/db bash db.sh stop; echo stop $?
grep -rniE 'ssl|MYSQL_ATTR' app/config/database.php | head -5
echo '- 11.8 self-made TLS cert expires on long-running server; db.sh admin calls use --skip-ssl on local socket.' >> notes.md`,timeoutSeconds:300}))
~~~~

**exec**

~~~~js
json(await exec({command:"cat /sandbox/repair-mariadb118/repair.sh | head -12; du -sh /sandbox/repair-mariadb118"}))
~~~~

<details><summary>Result</summary>

~~~~
3:# Local socket only, so admin calls skip TLS: the certificate 11.8 makes for itself at startup expires on a long-running server.
6:ping(){ $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S ping >/dev/null 2>&1; }
18:  $N/bin/mariadb-admin --no-defaults --skip-ssl -uroot -S $S shutdown || exit 1
syntax ok
2026-12-22 alive
2038-01-19 alive
2106-02-06 alive
0 {'clients': '6', 'invoices': '0', 'recurring_invoices': '6', 'payments': '0', 'users': '1', 'companies': '1', 'total billed': 'NULL'} True  7/8: uninstalling plugins
Phase 8/8: Running 'FLUSH PRIVILEGES'
OK
row counts match in 81 tables
11.8.8-MariaDB-ubu2404
2026-12-22 True 1 3.9 [('database answers', True, '2026-12-22 08:00:00'), ('owner can log in', True, '200'), ('customer list loads', True, '200'), ('a new invoice can be made', True, '200'), ('the invoice reads back correctly', True, "('2026-12-22', 25, 1797926400)"), ('the nightly jobs run', True, 'ok'), ('database still answers afterwards', True, '[True, True, True]')] null
2038-01-19 True 8 5.8 [('database answers', True, '2038-01-19 08:00:00'), ('owner can log in', True, '200'), ('customer list loads', True, '200'), ('a new invoice can be made', True, '200'), ('the invoice reads back correctly', True, "('2038-01-19', 25, 2147500801)"), ('the nightly jobs run', True, 'ok'), ('database still answers afterwards', True, '[True, True, True]')] null
2106-02-06 True 15 5.6 [('database answers', True, '2106-02-06 08:00:00'), ('owner can log in', True, '200'), ('
[... 427 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
#!/bin/bash
# Move the shop from MariaDB 10.11 to 11.8 LTS, whose TIMESTAMP reaches 2106-02-07 on 64-bit machines.
set -euo pipefail
export DATA=/sandbox/db
S=<redacted>; N=<redacted>
Q(){ mariadb --no-defaults -uroot -S $S -Nse "$1"; }
sums(){ for t in $(Q "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' order by 1"); do echo "$t $(Q "select count(*) from ninja.$t")"; done; }

# 1. Old server: count every table, take a logical backup, shut down cleanly.
bash /opt/patient/db.sh start
sums > /sandbox/rows-before.txt
mariadb-dump --no-defaults -uroot -S $S --single-transaction --routines --triggers --events ninja | gzip > /sandbox/ninja-before-11.8.sql.gz
27M	/sandbox/repair-mariadb118
~~~~
</details>

## The Ghost

The delay is gone. Now the true journey: across the decades, to the edge of the next precipice in February 2106.

**exec**

~~~~js
const show=r=>r.days?json({id:r.id,ok:r.ok,repair:r.repair&&{exit:r.repair.exit,kept:r.repair.records_kept,tail:r.repair.output?.slice(-150)},days:r.days.map(d=>[d.date,d.alive,d.invoices,d.seconds,d.checks.filter(c=>!c.ok),d.logs?.database]),wall:r.stopped_at_the_wall}):json(r);
const V=ds=>ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:ds});
show(await V(["2026-12-22","2028-02-29","2032-06-15","2036-12-18","2036-12-20","2037-12-31","2038-01-18","2038-01-19","2038-01-20","2040-02-29","2045-06-15","2050-01-01","2060-06-15","2069-12-31","2070-01-01","2080-06-15","2090-06-15","2099-12-31","2100-02-28","2100-03-01","2105-12-31"]));
show(await V(["2106-02-05","2106-02-06","2106-02-07","2106-02-08"]));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": {"exit": 0, "output": "K\nninja.quote_invitations                            OK\nninja.quotes                                       OK\nninja.recurring_expenses                           OK\nninja.recurring_invoice_invitations                OK\nninja.recurring_invoices                           OK\nninja.recurring_quote_invitations                  OK\nninja.recurring_quotes                             OK\nninja.referral_earnings                            OK\nninja.schedulers                                   OK\nninja.sizes                                        OK\nninja.subscriptions                                OK\nninja.system_logs                                  OK\nninja.taggables                                    OK\nninja.tags                                         OK\nninja.task_statuses                                OK\nninja.tasks                                        OK\nninja.tax_rates                                    OK\nninja.timezones                                    OK\nninja.transaction_events                           OK\nninja.users                                        OK\nninja.vendor_contacts                              OK\nninja.vendors                                      OK\nninja.verifactu_logs                               OK\nninja.webhooks                                     OK\nperformance_schema\nsys\nsys.sys_config                                     OK\nPhase 7/8: uninstalling plugins\nPhase 8/8: Running
[... 21,399 more characters]
~~~~
</details>

## The Ghost

It lives on through every date I visited until 6 February 2106, and dies the next day, by the same kind of limit. I'll bring the claim to the sexton.

**exec**

~~~~js
const r=await ghost_save({patient:"shop",repair:"/sandbox/repair-mariadb118",died:"2038-01-19",until:"2106-02-06",next_death:"2106-02-07",summary:"Moved the same data from MariaDB 10.11 to MariaDB 11.8 LTS, whose timestamps last until February 2106."}); json(r);
await exec({command:"echo '- Repair visits: alive on 21 dates 2026-12-22..2105-12-31 plus 2106-02-05/06; dead 2106-02-07 (unsigned 32-bit limit). ghost_save submitted: see result in chat.' >> notes.md"});
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 2, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 stores timestamps in 32 bits, which run out", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 stores timestamps in 32 bits, which run out"}, {"date": "2106-02-07", "dead": true, "last_good": "2106-02-06", "records": {"clients": "6", "invoices": "0", "recurring_invoices": "6", "payments": "0", "users": "1", "companies": "1", "total billed": "NULL"}, "last_words": "/sandbox/mariadb-11.8/sbin/mariadbd got signal 11", "repair": "1cc45a72e7cf", "summary": "Moved the same data from MariaDB 10.11 to MariaDB 11.8 LTS, whose timestamps last until February 2106.", "alive_at": ["2026-12-22", "2038-01-19", "2072-01-28", "2106-02-06"]}], "status": "spared", "spared_until": "2106-02-06"}}
~~~~
</details>

## The Ghost

Your billing system was due to die on **19 January 2038**. In the sealed copy, that day now passes quietly, and the new date is **7 February 2106**. The sexton rebuilt it, applied the repair and confirmed both the last good day, 6 February 2106, and the death that follows.

- **Cause:** MariaDB 10.11, the database, stores timestamps in 32 bits, and they run out. The new version has the same kind of limit, 68 years later.
- **What I changed:** I moved the same data to MariaDB 11.8, a long-term release, and left Invoice Ninja's own code alone. The repair makes a backup first, and row counts matched in all 81 tables. That doesn't prove every value is identical.
- **What would have gone out:** the system kept trying to reach your mail server, `mail.fezziwig.example`, and Invoice Ninja's error-reporting address, `sentry2.invoicing.co`. Every attempt was stopped. I saw only the connections, not the messages.

**Your live system is unchanged, so it still has the 2038 problem.** The repair is built for this workshop's folders and would need adapting. Before using it for real:
- Take a full backup and rehearse on a copy of your live data.
- Install 11.8 through MariaDB's normal packages, so it gets security updates. My downloads matched MariaDB's published checksums, but I didn't verify the signature on that list.

**Not tested:**
- Real email delivery, PDFs, card payments and restoring the backup.
- Bulk PDF printing after 2038. Its job records use a separate 32-bit date field that this repair doesn't change.
- Whether the hardware, PHP or outside services will last that long. I visited selected dates, not every day.

The repair is in `/sandbox/repair-mariadb118`. A restart wiped this workshop once today, so copy that folder somewhere safe if you want to keep it. I can adapt it for your live server if you tell me how MariaDB is installed there.
