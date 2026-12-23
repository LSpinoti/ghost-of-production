## You

Our billing system runs fine today. How long will it live, and can you change that?

## The Ghost

I'll read the ghost skill first, then look over the workshop.

**exec**

~~~~js
const s = await skills.read("ghost"); text(s); text(await exec({command:"pwd; ls -la; find . -type f -not -path '*/node_modules/*' -not -path '*/.git/*' | head -100"})); return null;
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

No earlier notes, so I begin fresh: reading the patient, and looking widely across the decades.

**exec**

~~~~js
text(await exec({command:"cd /opt/patient; ls -la . app db; echo ---; cat db.sh; echo ---; sed -E 's/(PASS[A-Z]*=).*/\\1[hidden]/' env.sh; echo ---; cat probe.py; echo ---; uname -m; cat /etc/os-release | head -4; php -v; which mariadbd mysqld; mariadbd --version"})); return null;
~~~~

**exec**

~~~~js
text(await ghost_visit.describe()); const r = await ghost_visit({patient:"shop",dates:["2026-12-23","2027-12-23","2028-02-29","2029-12-23","2031-12-23","2034-12-23","2037-12-23","2038-01-20","2040-12-23","2050-12-23"]}); text(r); return null;
~~~~

<details><summary>Result</summary>

~~~~
.:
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
-rw-r--r--   1 sandbox sandbox   7729 Nov 27 20:27 CONTRIBUTING.md
-rw-r--r--   1 sandbox sandbox   3891 Nov 27 20:27 LICENSE
[... 11,759 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"source":"openclaw","name":"ghost_visit","label":"Visit the future","description":"Run the original software on the given future dates, in order, in a brand-new OpenShell sandbox with no network. Returns whether it was alive on each date, what failed, its logs, and everything it tried to send. Optionally applies a repair directory from your workshop first.","parameters":{"type":"object","required":["dates"],"properties":{"patient":{"anyOf":[{"type":"string","const":"shop"},{"type":"string","const":"requests"}],"description":"Which patient: shop (default) or requests"},"dates":{"type":"array","items":{"type":"string","pattern":"^\\d{4}-\\d{2}-\\d{2}$","description":"Date to visit"},"minItems":1,"maxItems":60},"jobs":{"type":"boolean","description":"Also run its scheduled jobs: invoices, reminders, emails. Default true."},"repair":{"type":"string","description":"Directory under /sandbox that contains repair.sh"}}},"callableName":"ghost_visit"}
{"ok": true, "repair": null, "days": [{"date": "2026-12-23", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-23 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-23', 25, 1798012800)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}, {"check": "database still answers 
[... 11,616 more characters]
~~~~
</details>

## The Ghost

The grave lies between Christmas 2037 and 20 January 2038. I'll narrow it to the day, check for earlier deaths in the gaps, and see which newer databases I can fetch.

**exec**

~~~~js
const r = await ghost_visit({patient:"shop",dates:["2026-12-31","2027-01-01","2028-12-31","2030-06-15","2032-02-29","2033-06-15","2035-06-15","2036-02-29","2036-12-31","2038-01-01","2038-01-17","2038-01-18","2038-01-19","2038-01-20"]}); 
text({ok:r.ok,id:r.id,wall:r.stopped_at_the_wall,err:r.error,days:(r.days||[]).map(d=>({date:d.date,alive:d.alive,failed:d.checks.filter(c=>!c.ok),db:d.logs&&d.logs.database}))}); if(!r.days) text(r); return null;
~~~~

**exec**

~~~~js
text(await exec({command:["for v in 11.8 12.3 11.4; do for h in deb.mariadb.org mirror.mariadb.org/repo; do echo \"== $h/$v\"; curl -sSL -m 25 https://$h/$v/ubuntu/dists/noble/main/binary-arm64/Packages -o /tmp/P-$v -w '%{http_code} %{size_download}\\n'; awk '/^Package: (mariadb-server|mariadb-server-core|mariadb-client-core|mariadb-common|libmariadb3|mariadb-client)$/{p=1} p&&/^(Package|Version|Filename|Size|SHA256|Depends):/{print} /^$/{p=0}' /tmp/P-$v | cut -c1-500; done; done","dpkg -l | grep -i -E 'mariadb|galera|liburing|libpcre2|libfmt|faketime'","df -h /sandbox | tail -1; ls /opt/patient/app/bootstrap /opt/patient/app/storage","ldd /usr/sbin/mariadbd"].join("\n"),timeoutSeconds:170})); return null;
~~~~

<details><summary>Result</summary>

~~~~
{"days":[]}
{"ok": true, "repair": null, "days": [{"date": "2026-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-31', 25, 1798704000)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}, {"check": "database still answers afterwards", "ok": true, "note": "[True, True, True]"}], "invoices": "7", "seconds": 5.3}, {"date": "2027-01-01", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-01-01 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2027-01-01', 25, 1798790400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}, {"check": "database still answers afterwards", "ok": true, "note": "[True, True, True]"}], "invoices": "8", "seconds": 3.8}, {"date": "2028-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2028-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new
[... 10,950 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
== deb.mariadb.org/11.8
200 133581
Package: libmariadb3
Version: 1:11.8.10+maria~ubu2404
Depends: mariadb-common, libc6 (>= 2.34), libssl3t64 (>= 3.0.0), zlib1g (>= 1:1.1.4)
Filename: pool/main/m/mariadb/libmariadb3_11.8.10+maria~ubu2404_arm64.deb
Size: 158498
SHA256: c8b419f327d9fd73c9e110ed8c65248696cc1b1fc25c8709bfb552c66240292c
Package: libmariadb3
Version: 1:11.8.9+maria~ubu2404
Depends: mariadb-common, libc6 (>= 2.34), libssl3t64 (>= 3.0.0), zlib1g (>= 1:1.1.4)
Filename: pool/main/m/mariadb/libmariadb3_11.8.9+maria~ubu2404_arm64.deb
Size: 156696
SHA256: c43b4efdeb7edc0a3c90c9ec0b6370cce245e997469c0dc37e15a4844bf052a9
Package: mariadb-client
Version: 1:11.8.10+maria~ubu2404
Depends: debianutils (>= 1.6), libconfig-inifiles-perl, mariadb-client-core (>= 1:11.8.10+maria~ubu2404), mariadb-common, perl:any, libc6 (>= 2.38), libgcc-s1 (>= 3.3.1), libpcre2-posix3 (>= 10.34), libssl3t64 (>= 3.0.0), libstdc++6 (>= 13.1), zlib1g (>= 1:1.1.4)
Filename: pool/main/m/mariadb/mariadb-client_11.8.10+maria~ubu2404_arm64.deb
Size: 1936196
SHA256: 319adf43974b2cc642f16ae6b2b978a3a1e8958bed208767e0e2019ec43acf6f
Package: mariadb-client
Version: 1:11.8.9+maria~ubu2404
Depends: debianutils (>= 1.6), libconfig-inifiles-perl, mariadb-client-core (>= 1:11.8.9+maria~ubu2404), mariadb-common, perl:any, libc6 (>= 2.38), libgcc-s1 (>= 3.3.1), libpcre2-posix3 (>= 10.34), libssl3t64 (>= 3.0.0), libstdc++6 (>= 13.1), zlib1g (>= 1:1.1.4)
Filename: pool/main/m/mariadb/mariadb-client_11.8.9+maria~ubu2404
[... 33,319 more characters]
~~~~
</details>

## The Ghost

The day is 19 January 2038: alive on the 18th, dead on the 19th. I'll confirm the cause in the database binary, then ask the sexton to check it, and fetch the maintainers' long-term release, 11.8.

**exec**

~~~~js
text(await exec({command:"grep -a -o \"This server doesn't support dates later than 2038\" /usr/sbin/mariadbd | head -1; cat > /sandbox/notes.md <<'E'\n# 2026-12-23 shop\n- Alive 2038-01-18, dead 2038-01-19 08:00 (signal 11); from 01-20 mariadbd 10.11.14 refuses to start: 'doesn't support dates later than 2038'.\n- Wall: mail.fezziwig.example:587, sentry2.invoicing.co:443\n- Repair plan: MariaDB 11.8 LTS (noble arm64 debs) + mariadb-upgrade, wide TIMESTAMP to 2106.\nE"}));
text(await ghost_bury({patient:"shop",died:"2038-01-19",last_good:"2038-01-18",cause:"MariaDB 10.11 cannot handle dates past the 32-bit limit of 2038."})); return null;
~~~~

**exec**

~~~~js
text(await exec({command:["mkdir -p /sandbox/repair-mariadb118/debs /tmp/x && cd /sandbox/repair-mariadb118/debs","B=https://deb.mariadb.org/11.8/ubuntu","for p in mariadb-server-core mariadb-server mariadb-client mariadb-client-core libmariadb3; do f=${p}_11.8.10+maria~ubu2404_arm64.deb; curl -fsSL -m 60 -o $f $B/pool/main/m/mariadb/$f; want=$(awk -v p=\"Filename: pool/main/m/mariadb/$f\" '$0==p{f=1} f&&/^SHA256/{print $2;exit}' /tmp/P-11.8); [ \"$want\" ] || want=$(curl -fsSL $B/dists/noble/main/binary-arm64/Packages | awk -v p=\"Filename: pool/main/m/mariadb/$f\" '$0==p{f=1} f&&/^SHA256/{print $2;exit}'); echo \"$want  $f\" | sha256sum -c; dpkg-deb -x $f /tmp/x; done","find /tmp/x -type f | grep -E 'bin/(mariadbd|mariadb|mariadb-admin|mariadb-upgrade|mariadb-check|mariadb-dump)$|errmsg.sys|maria_add|system_tables' | grep -v -E 'share/mysql/[a-z]+/errmsg' ; ls -d /tmp/x/usr/share/*; du -sh /tmp/x","ldd /tmp/x/usr/sbin/mariadbd | grep 'not found'; ldd /tmp/x/usr/bin/mariadb | grep 'not found'; /tmp/x/usr/sbin/mariadbd --version; ls /usr/lib/aarch64-linux-gnu | grep aio"].join("\n"),timeoutSeconds:200})); return null;
~~~~

<details><summary>Result</summary>

~~~~
This server doesn't support dates later than 2038
{"ok": true, "stone": {"id": 1, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 cannot handle dates past the 32-bit limit of 2038.", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-23", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 cannot handle dates past the 32-bit limit of 2038."}], "status": "buried"}}
~~~~
</details>

<details><summary>Result</summary>

~~~~
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 0 ms: Couldn't connect to server
mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb: FAILED open or read
sha256sum: mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb: No such file or directory
sha256sum: WARNING: 1 listed file could not be read
dpkg-deb: error: failed to read archive 'mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb': No such file or directory
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 0 ms: Couldn't connect to server
mariadb-server_11.8.10+maria~ubu2404_arm64.deb: FAILED open or read
sha256sum: mariadb-server_11.8.10+maria~ubu2404_arm64.deb: No such file or directory
sha256sum: WARNING: 1 listed file could not be read
dpkg-deb: error: failed to read archive 'mariadb-server_11.8.10+maria~ubu2404_arm64.deb': No such file or directory
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 1 ms: Couldn't connect to server
mariadb-client_11.8.10+maria~ubu2404_arm64.deb: FAILED open or read
sha256sum: mariadb-client_11.8.10+maria~ubu2404_arm64.deb: No such file or directory
sha256sum: WARNING: 1 listed file could not be read
dpkg-deb: error: failed to read archive 'mariadb-client_11.8.10+maria~ubu2404_arm64.deb': No such file or directory
curl: (7) Failed to connect to mirrors.cicku.me port 443 after 0 ms: Couldn't connect to server
mariadb-client-core_11.8.10+maria~ubu2404_arm64.deb: FAILED open or read
sha256sum: mariadb-client-core_11.8.10
[... 909 more characters]
~~~~
</details>

## The Ghost

The sexton has accepted the burial. The download was redirected to a mirror I'm not allowed to reach, so I'll use MariaDB's own archive, which is on the permitted list.

**exec**

~~~~js
text(await exec({command:["cd /sandbox/repair-mariadb118/debs","get(){ f=$1; want=$2; shift 2; for u in \"$@\"; do curl -fsSL -m 80 -o $f \"$u\" && echo \"$want  $f\" | sha256sum -c && return 0; done; echo \"MISSING $f\"; rm -f $f; }","for p in mariadb-server-core mariadb-server mariadb-client mariadb-client-core libmariadb3; do f=${p}_11.8.10+maria~ubu2404_arm64.deb; w=$(awk -v p=\"Filename: pool/main/m/mariadb/$f\" '$0==p{f=1} f&&/^SHA256/{print $2;exit}' /tmp/P-11.8); get $f \"$w\" https://archive.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/$f https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/$f; done","curl -fsSL -m 40 http://ports.ubuntu.com/dists/noble/main/binary-arm64/Packages.gz | gunzip | awk '/^Package: libaio1t64$/{p=1} p&&/^(Filename|SHA256)/{print} /^$/{p=0}' | tee /tmp/aio","fn=$(awk '/^Filename/{print $2}' /tmp/aio); get $(basename $fn) $(awk '/^SHA256/{print $2}' /tmp/aio) http://ports.ubuntu.com/$fn https://ports.ubuntu.com/$fn","for d in *.deb; do dpkg-deb -x $d /tmp/x; done; ls -la","find /tmp/x | grep -E 'bin/(mariadbd|mariadb|mariadb-admin|mariadb-upgrade|mariadb-check|mariadb-dump)$|libaio|english/errmsg|plugin$|system_tables'; du -sh /tmp/x","export LD_LIBRARY_PATH=<redacted>; ldd /tmp/x/usr/sbin/mariadbd | grep 'not found'; ldd /tmp/x/usr/bin/mariadb | grep 'not found'; /tmp/x/usr/sbin/mariadbd --no-defaults --version"].join("\n"),timeoutSeconds:400})); return null;
~~~~

<details><summary>Result</summary>

~~~~
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 1 ms: Couldn't connect to server
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 1 ms: Couldn't connect to server
MISSING mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
mariadb-server_11.8.10+maria~ubu2404_arm64.deb: OK
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 1 ms: Couldn't connect to server
curl: (7) Failed to connect to mirrors.cicku.me port 443 after 1 ms: Couldn't connect to server
MISSING mariadb-client_11.8.10+maria~ubu2404_arm64.deb
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 1 ms: Couldn't connect to server
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 1 ms: Couldn't connect to server
MISSING mariadb-client-core_11.8.10+maria~ubu2404_arm64.deb
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 1 ms: Couldn't connect to server
curl: (7) Failed to connect to mariadb.mirror.globo.tech port 443 after 2 ms: Couldn't connect to server
MISSING libmariadb3_11.8.10+maria~ubu2404_arm64.deb
curl: (7) Failed to connect to ports.ubuntu.com port 80 after 103 ms: Couldn't connect to server

gzip: stdin: unexpected end of file
basename: missing operand
Try 'basename --help' for more information.
MISSING http://ports.ubuntu.com/
total 2972
drwxr-xr-x 2 sandbox sandbox    4096 Dec 23 16:35 .
drwxr-xr-x 3 sandbox sandbox    4096 Dec 23 16:34 ..
-rw-r--r-- 1 sandbox sandbox 3033150 Dec 23 16:35 mariadb-server_11.8.
[... 244 more characters]
~~~~
</details>

## The Ghost

The archive serves some files itself and redirects others to a blocked host. One file arrived intact, so I'll retry the permitted hosts and accept only direct answers with matching checksums.

**exec**

~~~~js
text(await exec({command:["cd /sandbox/repair-mariadb118/debs","get(){ f=$1; want=$2; shift 2; for i in 1 2 3 4 5 6; do for u in \"$@\"; do c=$(curl -sS -m 60 -o $f -w '%{http_code} %{redirect_url}' \"$u\"); if echo \"$want  $f\" | sha256sum -c >/dev/null 2>&1; then echo \"OK $f via $u\"; return 0; fi; echo \"try $i: $c\"; done; sleep 1; done; echo \"MISSING $f\"; rm -f $f; }","for p in mariadb-server-core mariadb-client mariadb-client-core libmariadb3; do f=${p}_11.8.10+maria~ubu2404_arm64.deb; w=$(awk -v p=\"Filename: pool/main/m/mariadb/$f\" '$0==p{f=1} f&&/^SHA256/{print $2;exit}' /tmp/P-11.8); get $f \"$w\" https://archive.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/$f https://deb.mariadb.org/11.8/ubuntu/pool/main/m/mariadb/$f https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/$f; done","curl -sS -m 60 -o /tmp/N.gz -w '%{http_code} %{size_download}\\n' https://ports.ubuntu.com/dists/noble/main/binary-arm64/Packages.gz; gunzip -c /tmp/N.gz | awk '/^Package: libaio1t64$/{p=1} p&&/^(Filename|SHA256)/{print} /^$/{p=0}' | tee /tmp/aio","fn=$(awk '/^Filename/{print $2}' /tmp/aio); [ \"$fn\" ] && get $(basename $fn) $(awk '/^SHA256/{print $2}' /tmp/aio) https://ports.ubuntu.com/$fn","ls -la"].join("\n"),timeoutSeconds:400})); return null;
~~~~

<details><summary>Result</summary>

~~~~
try 1: 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 1: 301 https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 1: 302 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 2: 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 2: 301 https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 2: 302 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 3: 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 3: 301 https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 3: 302 https://mariadb.mirrors.ovh.net/MariaDB/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 4: 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
try 4: 301 https://mirror.mariadb.org/repo/11.8/ubuntu/pool/main/m/mariadb/mariadb-server-core_11.8.10+maria~ubu2404_a
[... 8,939 more characters]
~~~~
</details>

## The Ghost

libaio is in hand. 11.8.10 itself mostly redirects off-limits, so I'll see which 11.8 releases the permitted hosts serve directly.

**exec**

~~~~js
text(await exec({command:["A=https://archive.mariadb.org","for v in 11.8.10 11.8.9 11.8.8 11.8.7 11.8.6 11.8.5 11.8.4 11.8.3 11.8.2; do for p in mariadb-server-core mariadb-client mariadb-client-core libmariadb3 mariadb-server; do echo \"$v $p $(curl -sS -m 15 -r 0-99 -o /dev/null -w '%{http_code} %{redirect_url}' $A/mariadb-$v/repo/ubuntu/pool/main/m/mariadb/${p}_$v+maria~ubu2404_arm64.deb | cut -c1-60)\"; done; done","for u in $A/mariadb-11.8.9/ $A/mariadb-11.8.6/ https://mirror.mariadb.org/ ; do echo \"== $u\"; curl -sS -m 15 $u | sed 's/<[^>]*>/ /g' | grep -v '^ *$' | head -30; done"].join("\n"),timeoutSeconds:250})); return null;
~~~~

<details><summary>Result</summary>

~~~~
11.8.10 mariadb-server-core 206 
11.8.10 mariadb-client 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/po
11.8.10 mariadb-client-core 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/po
11.8.10 libmariadb3 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/po
11.8.10 mariadb-server 302 https://hasky.mariadb.org/mariadb-11.8.10/repo/ubuntu/po
11.8.9 mariadb-server-core 302 https://hasky.mariadb.org/mariadb-11.8.9/repo/ubuntu/poo
11.8.9 mariadb-client 302 https://hasky.mariadb.org/mariadb-11.8.9/repo/ubuntu/poo
11.8.9 mariadb-client-core 206 
11.8.9 libmariadb3 302 https://hasky.mariadb.org/mariadb-11.8.9/repo/ubuntu/poo
11.8.9 mariadb-server 302 https://hasky.mariadb.org/mariadb-11.8.9/repo/ubuntu/poo
11.8.8 mariadb-server-core 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/poo
11.8.8 mariadb-client 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/poo
11.8.8 mariadb-client-core 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/poo
11.8.8 libmariadb3 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/poo
11.8.8 mariadb-server 302 https://hasky.mariadb.org/mariadb-11.8.8/repo/ubuntu/poo
11.8.7 mariadb-server-core 302 https://hasky.mariadb.org/mariadb-11.8.7/repo/ubuntu/poo
11.8.7 mariadb-client 302 https://hasky.mariadb.org/mariadb-11.8.7/repo/ubuntu/poo
11.8.7 mariadb-client-core 206 
11.8.7 libmariadb3 302 https://hasky.mariadb.org/mariadb-11.8.7/repo/ubuntu/poo
11.8.7 mariadb-server 302 https://hasky.mariadb.org/mariad
[... 4,705 more characters]
~~~~
</details>

## The Ghost

The archive varies between requests: the core server package was served directly this time. I'll keep asking it, gently.

**exec**

~~~~js
text(await exec({command:["cd /sandbox/repair-mariadb118/debs","curl -fsSL https://deb.mariadb.org/11.8/ubuntu/dists/noble/main/binary-arm64/Packages -o /tmp/P118","for i in $(seq 60); do left=0; for p in mariadb-server-core mariadb-client-core mariadb-client libmariadb3; do f=${p}_11.8.10+maria~ubu2404_arm64.deb; [ -f $f ] && continue; left=1; w=$(awk -v p=\"Filename: pool/main/m/mariadb/$f\" '$0==p{f=1} f&&/^SHA256/{print $2;exit}' /tmp/P118); c=$(curl -sS -m 90 -o /tmp/dl -w '%{http_code}' https://archive.mariadb.org/mariadb-11.8.10/repo/ubuntu/pool/main/m/mariadb/$f); if [ $c = 200 ] && echo \"$w  /tmp/dl\" | sha256sum -c >/dev/null 2>&1; then mv /tmp/dl $f; echo \"OK round $i $f\"; fi; done; [ $left = 0 ] && break; sleep 2; done","ls -la; for d in *.deb; do dpkg-deb -x $d /tmp/x; done; find /tmp/x | grep -E 'bin/(mariadbd|mariadb|mariadb-admin|mariadb-upgrade|mariadb-check|mariadb-dump)$|libaio|english/errmsg|libmariadb.so'; du -sh /tmp/x"].join("\n"),timeoutSeconds:500})); return null;
~~~~

<details><summary>Result</summary>

~~~~
OK round 5 mariadb-client_11.8.10+maria~ubu2404_arm64.deb
OK round 14 mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
OK round 18 libmariadb3_11.8.10+maria~ubu2404_arm64.deb
OK round 34 mariadb-client-core_11.8.10+maria~ubu2404_arm64.deb
total 13384
drwxr-xr-x 2 sandbox sandbox    4096 Dec 23 16:39 .
drwxr-xr-x 3 sandbox sandbox    4096 Dec 23 16:34 ..
-rw-r--r-- 1 sandbox sandbox    7216 Dec 23 16:36 libaio1t64_0.3.113-6build1_arm64.deb
-rw-r--r-- 1 sandbox sandbox  158498 Dec 23 16:38 libmariadb3_11.8.10+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox 1110306 Dec 23 16:39 mariadb-client-core_11.8.10+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox 1936196 Dec 23 16:37 mariadb-client_11.8.10+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox 7440732 Dec 23 16:38 mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb
-rw-r--r-- 1 sandbox sandbox 3033150 Dec 23 16:35 mariadb-server_11.8.10+maria~ubu2404_arm64.deb
/tmp/x/usr/sbin/mariadbd
/tmp/x/usr/bin/mariadb-upgrade
/tmp/x/usr/bin/mariadb-check
/tmp/x/usr/bin/mariadb
/tmp/x/usr/bin/mariadb-admin
/tmp/x/usr/bin/mariadb-dump
/tmp/x/usr/share/doc/libaio1t64
/tmp/x/usr/share/doc/libaio1t64/copyright
/tmp/x/usr/share/doc/libaio1t64/changelog.Debian.gz
/tmp/x/usr/share/mariadb/english/errmsg.sys
/tmp/x/usr/lib/aarch64-linux-gnu/libmariadb.so.3
/tmp/x/usr/lib/aarch64-linux-gnu/libaio.so.1t64.0.2
/tmp/x/usr/lib/aarch64-linux-gnu/libaio.so.1t64
112M	/tmp/x

(took 1m41s)
~~~~
</details>

## The Ghost

All packages are here with matching checksums. Now I'll build the repair, rehearse it on a scratch copy, and compare full data dumps from before and after.

**exec**

~~~~js
const dbsh = `#!/bin/bash
# db.sh start|stop ; MariaDB 11.8 LTS, same socket, port and settings as the original db.sh
D=\${DATA:-/sandbox/db}; S=<redacted>; M=<redacted>
A="$M/bin/mariadb-admin --no-defaults -uroot -S $S"
export LD_LIBRARY_PATH=$M/lib/aarch64-linux-gnu
case $1 in
 start) [ -S $S ] && $A ping >/dev/null 2>&1 && exit 0; rm -f $S
  # innodb-snapshot-isolation=OFF keeps the 10.11 behaviour the app was running with
  nohup $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --character-sets-dir=$M/share/mariadb/charsets --plugin-dir=$M/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 --innodb-snapshot-isolation=OFF >/tmp/patient-db.log 2>&1 &
  for i in $(seq 150); do $A ping >/dev/null 2>&1 && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) $A shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
`;
const repair = `#!/bin/bash
# Replace MariaDB 10.11 (32-bit TIMESTAMP, ends 2038) with MariaDB 11.8 LTS (64-bit builds reach 2106).
set -euo pipefail
export DATA=\${DATA:-/sandbox/db}
M=<redacted>
sha256sum -c SHA256SUMS
mkdir -p $M
for d in debs/*.deb; do dpkg-deb -x "$d" $M; done
install -m 755 db.sh /sandbox/db.sh
bash /sandbox/db.sh start
LD_LIBRARY_PATH=$M/usr/lib/aarch64-linux-gnu $M/usr/bin/mariadb-upgrade --no-defaults -uroot -S /tmp/patient-db.sock --force
bash /sandbox/db.sh stop
echo "MariaDB 11.8 in place, tables upgraded"
`;
const w = async (p,c)=>exec({command:`cat > ${p} <<'EOFX'\n${c}EOFX\nchmod +x ${p}`});
await w("/sandbox/repair-mariadb118/db.sh",dbsh); await w("/sandbox/repair-mariadb118/repair.sh",repair);
text(await exec({command:["cd /sandbox/repair-mariadb118 && sha256sum debs/*.deb > SHA256SUMS","rm -rf /tmp/t && cp -r /opt/patient/db /tmp/t; export DATA=/tmp/t","dump(){ mariadb-dump --no-defaults -uroot -S /tmp/patient-db.sock --skip-dump-date --skip-comments --no-create-info --order-by-primary --hex-blob ninja > $1; }","bash /opt/patient/db.sh start; dump /tmp/before.sql; mariadb --no-defaults -uroot -S /tmp/patient-db.sock -Nse \"select data_type,count(*) from information_schema.columns where table_schema='ninja' and data_type in ('timestamp','datetime','int') group by 1; select count(*) from information_schema.tables where table_schema='ninja'\"; bash /opt/patient/db.sh stop","bash repai
[... 591 more characters]
~~~~

<details><summary>Result</summary>

~~~~
datetime	58
int	434
timestamp	184
81
repair exit 0
sys.sys_config                                     OK
Phase 7/8: uninstalling plugins
Phase 8/8: Running 'FLUSH PRIVILEGES'
OK
MariaDB 11.8 in place, tables upgraded
sys.statements_with_errors_or_warnings             OK
sys.x$statements_with_errors_or_warnings           OK
ninja.failed_jobs                                  OK
11.8.10-MariaDB-ubu2404	2106-02-07 06:28:15	4102444800
353174 /tmp/before.sql
353174 /tmp/after.sql
706348 total
a8225f8e6ad1236991bdd88e0aef335e75f46de6f1689188cae3cab77131a4d3  /tmp/before.sql
a8225f8e6ad1236991bdd88e0aef335e75f46de6f1689188cae3cab77131a4d3  /tmp/after.sql
IDENTICAL
2026-12-23 16:39:30 0 [Warning] failed to retrieve the MAC address
2026-12-23 16:39:30 0 [Warning] mariadbd: io_uring_queue_init() failed with EPERM: sysctl kernel.io_uring_disabled has the value 2, or 1 and the user of the process is not a member of sysctl kernel.io_uring_group. (see man 2 io_uring_setup).
~~~~
</details>

## The Ghost

The rehearsal worked, and the dumps of the app's data are byte-for-byte identical. Now to carry the repaired copy past the old grave and on to the new limit, February 2106.

**exec**

~~~~js
let r = await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2026-12-23","2032-02-29","2038-01-18","2038-01-19","2038-01-20","2038-02-28","2040-02-29","2050-12-23","2060-06-15","2070-01-01","2080-02-29","2090-06-15","2100-02-28","2100-03-01","2105-12-31","2106-02-01","2106-02-05","2106-02-06","2106-02-07","2106-02-08"]}); if(typeof r==="string") r=JSON.parse(r); 
if(!r.days) text(r); else text({ok:r.ok,id:r.id,repair:r.repair&&{...r.repair,output:(r.repair.output||"").slice(-150)},wall:r.stopped_at_the_wall,err:r.error,days:r.days.map(d=>d.alive?d.date+" alive "+d.invoices:({date:d.date,failed:d.checks.filter(c=>!c.ok),logs:d.logs}))}); return null;
~~~~

<details><summary>Result</summary>

~~~~
{"ok":true,"id":"future-41d25dcc","repair":{"exit":1,"output":"12-23 16:39:44 0 [ERROR] mariadbd: Can't lock aria control file '/sandbox/db/aria_log_control' for exclusive use, error: 11. Will retry for 30 seconds","records":{"clients":"6","invoices":"0","recurring_invoices":"6","payments":"0","users":"1","companies":"1","total billed":"NULL"},"records_kept":true},"wall":[{"to":"mail.fezziwig.example:587","program":"php8.3","attempts":229},{"to":"sentry2.invoicing.co:443","program":"php8.3","attempts":1}],"days":["2026-12-23 alive 1","2032-02-29 alive 8","2038-01-18 alive 15","2038-01-19 alive 22","2038-01-20 alive 29","2038-02-28 alive 36","2040-02-29 alive 43","2050-12-23 alive 50","2060-06-15 alive 57","2070-01-01 alive 64","2080-02-29 alive 71","2090-06-15 alive 78","2100-02-28 alive 85","2100-03-01 alive 92","2105-12-31 alive 99","2106-02-01 alive 106","2106-02-05 alive 113","2106-02-06 alive 120","2106-02-07 alive 127","2106-02-08 alive 134"]}
~~~~
</details>

## The Ghost

Two things trouble me. The repair script exited with an error on a database lock, so that trip doesn't count. The copy also seems to live *past* the new limit, which I don't trust. I'll look at both.

**exec**

~~~~js
let r = await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2106-02-06","2106-02-07","2106-02-08","2110-06-15","2150-01-01"]}); if(typeof r==="string") r=JSON.parse(r); 
text({repair:r.repair,days:(r.days||[]).map(d=>({date:d.date,alive:d.alive,c:d.checks,logs:d.logs}))});
text(await exec({command:"ls -la /sandbox; ps aux | grep -i maria | grep -v grep; ls -la /tmp/patient-db* ; tail -5 /tmp/patient-db.log"})); return null;
~~~~

<details><summary>Result</summary>

~~~~
{"days":[]}
total 52
drwx------ 1 sandbox sandbox 4096 Dec 23 16:39 .
drwxr-xr-x 1 root    root    4096 Dec 23 16:32 ..
drwxr-xr-x 3 sandbox sandbox 4096 Dec 23 16:32 .agents
drwxr-xr-x 3 sandbox sandbox 4096 Dec 23 16:32 .openclaw
-rw-r--r-- 1 sandbox sandbox  600 Dec 23 16:32 AGENTS.md
-rw------- 1 sandbox sandbox   94 Dec 23 16:32 IDENTITY.md
-rw------- 1 sandbox sandbox  547 Dec 23 16:32 SOUL.md
-rw------- 1 sandbox sandbox  275 Dec 23 16:32 USER.md
-rwxr-xr-x 1 sandbox sandbox 1077 Dec 23 16:39 db.sh
drwxr-xr-x 6 sandbox sandbox 4096 Nov  9 22:02 mariadb-11.8
-rw-r--r-- 1 sandbox sandbox  315 Dec 23 16:34 notes.md
drwxr-xr-x 3 sandbox sandbox 4096 Dec 23 16:39 repair-mariadb118
drwxr-xr-x 3 sandbox sandbox 4096 Dec 23 16:32 skills
-rw-r--r-- 1 sandbox sandbox 3813 Dec 23 16:39 /tmp/patient-db.log
2026-12-23 16:39:31 0 [Note] InnoDB: Dumping buffer pool(s) to /tmp/t/ib_buffer_pool
2026-12-23 16:39:31 0 [Note] InnoDB: Buffer pool(s) dump completed at 261223 16:39:31
2026-12-23 16:39:31 0 [Note] InnoDB: Removed temporary tablespace data file: "./ibtmp1"
2026-12-23 16:39:31 0 [Note] Shutdown completed; log sequence number 2787791; transaction id 4368
2026-12-23 16:39:31 0 [Note] /sandbox/mariadb-11.8/usr/sbin/mariadbd: Shutdown complete
~~~~
</details>

## The Ghost

That trip returned nothing readable, so I'll repeat it and look at the raw reply.

**exec**

~~~~js
text(await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2106-02-06","2106-02-07","2106-02-08","2150-01-01"]})); return null;
~~~~

<details><summary>Result</summary>

~~~~
{"ok": false, "why": "2150-01-01 is outside 2020 to 2120"}
~~~~
</details>

## The Ghost

The tool only travels between 2020 and 2120. First the lock: I'll make the repair wait for the old database to let go completely, and log who's holding it.

**exec**

~~~~js
text(await exec({command:["cd /sandbox/repair-mariadb118","python3 - <<'E'\np='repair.sh'; s=open(p).read()\ns=s.replace('install -m 755 db.sh /sandbox/db.sh\\n','''# The old server must have released the data files before the new one opens them.\nfor i in $(seq 120); do pgrep -x mariadbd >/dev/null || break; [ $i = 1 ] && { echo \"waiting for old server:\"; ps -o pid,ppid,stat,etimes,args -C mariadbd || true; }; sleep 0.5; done\nif pgrep -x mariadbd >/dev/null; then echo \"old server still running after 60s\"; ps -o pid,ppid,stat,args -C mariadbd; exit 1; fi\ninstall -m 755 db.sh /sandbox/db.sh\n''')\nopen(p,'w').write(s)\nE","cat repair.sh"].join("\n")}));
const r=await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2026-12-23","2038-01-19","2106-02-06","2106-02-07","2106-02-08","2110-06-15"]}); text(r); return null;
~~~~

<details><summary>Result</summary>

~~~~
#!/bin/bash
# Replace MariaDB 10.11 (32-bit TIMESTAMP, ends 2038) with MariaDB 11.8 LTS (64-bit builds reach 2106).
set -euo pipefail
export DATA=${DATA:-/sandbox/db}
M=<redacted>
sha256sum -c SHA256SUMS
mkdir -p $M
for d in debs/*.deb; do dpkg-deb -x "$d" $M; done
# The old server must have released the data files before the new one opens them.
for i in $(seq 120); do pgrep -x mariadbd >/dev/null || break; [ $i = 1 ] && { echo "waiting for old server:"; ps -o pid,ppid,stat,etimes,args -C mariadbd || true; }; sleep 0.5; done
if pgrep -x mariadbd >/dev/null; then echo "old server still running after 60s"; ps -o pid,ppid,stat,args -C mariadbd; exit 1; fi
install -m 755 db.sh /sandbox/db.sh
bash /sandbox/db.sh start
LD_LIBRARY_PATH=$M/usr/lib/aarch64-linux-gnu $M/usr/bin/mariadb-upgrade --no-defaults -uroot -S /tmp/patient-db.sock --force
bash /sandbox/db.sh stop
echo "MariaDB 11.8 in place, tables upgraded"
{"ok": true, "repair": {"exit": 1, "output": "debs/libaio1t64_0.3.113-6build1_arm64.deb: OK\ndebs/libmariadb3_11.8.10+maria~ubu2404_arm64.deb: OK\ndebs/mariadb-client-core_11.8.10+maria~ubu2404_arm64.deb: OK\ndebs/mariadb-client_11.8.10+maria~ubu2404_arm64.deb: OK\ndebs/mariadb-server-core_11.8.10+maria~ubu2404_arm64.deb: OK\ndebs/mariadb-server_11.8.10+maria~ubu2404_arm64.deb: OK\nwaiting for old server:\n    PID    PPID STAT ELAPSED COMMAND\n     78       1 Sl         0 mariadbd --no-defaults --datadir=/sandbox/db --socket=<redacted> --port=3306 --bind-address=127.0.0.1 --
[... 14,344 more characters]
~~~~
</details>

## The Ghost

The health check's own stop command never reaches the old database, since its pkill pattern kills the shell running it first. I'm leaving the health check alone and will have the repair shut the old server down cleanly instead.

**exec**

~~~~js
text(await exec({command:["cd /sandbox/repair-mariadb118","python3 - <<'E'\np='repair.sh'; s=open(p).read()\ns=s.replace('# The old server must','# Shut the old server down cleanly if it is running.\\nif pgrep -x mariadbd >/dev/null; then bash /opt/patient/db.sh stop; fi\\n# The old server must')\nopen(p,'w').write(s)\nE","bash -n repair.sh && sed -n 9,17p repair.sh","cat >> /sandbox/notes.md <<'E'\n- deb.mariadb.org redirects to blocked mirrors; archive.mariadb.org serves debs directly only sometimes: retry.\n- probe.py stop() kills its own shell (pkill -f pattern) so old mariadbd survives; repair.sh must stop it with /opt/patient/db.sh stop. Runs with repair exit 1 do not count.\n- Rehearsal: ninja data dump identical before/after 11.8.10 upgrade.\nE"].join("\n")}));
const r=await ghost_visit({patient:"shop",repair:"/sandbox/repair-mariadb118",dates:["2026-12-23","2032-02-29","2038-01-18","2038-01-19","2038-01-20","2040-02-29","2050-12-23","2070-01-01","2100-03-01","2106-02-05","2106-02-06","2106-02-07","2106-02-08","2110-06-15"]});
const j=typeof r==="string"?JSON.parse(r):r; const o=j.days?j:(j.content?JSON.parse(j.content[0].text):j);
text({ok:o.ok,id:o.id,repair:o.repair&&{...o.repair,output:o.repair.output.slice(-300)},wall:o.stopped_at_the_wall,days:(o.days||[]).map(d=>({date:d.date,alive:d.alive,inv:d.invoices,now:d.checks[0].note,read:(d.checks.find(c=>/reads back/.test(c.check))||{}).note,failed:d.checks.filter(c=>!c.ok),logs:d.logs}))}); if(!o.days) text(r); return null;
~~~~

<details><summary>Result</summary>

~~~~
# Shut the old server down cleanly if it is running.
if pgrep -x mariadbd >/dev/null; then bash /opt/patient/db.sh stop; fi
# The old server must have released the data files before the new one opens them.
for i in $(seq 120); do pgrep -x mariadbd >/dev/null || break; [ $i = 1 ] && { echo "waiting for old server:"; ps -o pid,ppid,stat,etimes,args -C mariadbd || true; }; sleep 0.5; done
if pgrep -x mariadbd >/dev/null; then echo "old server still running after 60s"; ps -o pid,ppid,stat,args -C mariadbd; exit 1; fi
install -m 755 db.sh /sandbox/db.sh
bash /sandbox/db.sh start
LD_LIBRARY_PATH=$M/usr/lib/aarch64-linux-gnu $M/usr/bin/mariadb-upgrade --no-defaults -uroot -S /tmp/patient-db.sock --force
bash /sandbox/db.sh stop
{"ok":true,"id":"future-87a609aa","repair":{"exit":0,"output":" OK\nninja.verifactu_logs                               OK\nninja.webhooks                                     OK\nperformance_schema\nsys\nsys.sys_config                                     OK\nPhase 7/8: uninstalling plugins\nPhase 8/8: Running 'FLUSH PRIVILEGES'\nOK\nMariaDB 11.8 in place, tables upgraded","records":{"clients":"6","invoices":"0","recurring_invoices":"6","payments":"0","users":"1","companies":"1","total billed":"NULL"},"records_kept":true},"wall":[{"to":"mail.fezziwig.example:587","program":"php8.3","attempts":157},{"to":"sentry2.invoicing.co:443","program":"php8.3","attempts":6}],"days":[{"date":"2026-12-23","alive":true,"inv":"1","now":"2026-12-23 08:00:01","read":"('2026-12-2
[... 1,645 more characters]
~~~~
</details>

## The Ghost

The repair runs cleanly and dates copy correctly, but the database clock falls back to 1970 past 6 February, so I'm limiting the claim to that date and testing restarts at both boundaries.

**exec**

~~~~js
text(await exec({command:["rm -rf /tmp/t2; cp -r /opt/patient/db /tmp/t2; export DATA=/tmp/t2; cd /sandbox/repair-mariadb118; bash repair.sh >/tmp/r2.log 2>&1; echo repair $?","L=$(ls /usr/lib/*/faketime/libfaketime.so.1)","for d in 2038-01-19 2106-02-06 2106-02-07; do echo \"@$d 08:00:00\" > /tmp/clk; E=\"LD_PRELOAD=$L FAKETIME_TIMESTAMP_FILE=/tmp/clk FAKETIME_NO_CACHE=1 FAKETIME_DONT_FAKE_MONOTONIC=1\"; echo \"== cold start $d\"; env $E bash /sandbox/db.sh start | grep -E 'ERROR' | head -3; mariadb --no-defaults -uroot -S /tmp/patient-db.sock -Nse 'select now(), (select count(*) from ninja.clients)' 2>&1; pkill -x mariadbd; for i in $(seq 80); do pgrep -x mariadbd >/dev/null || break; sleep 0.2; done; pkill -9 -x mariadbd; rm -f /tmp/patient-db.sock; done; rm -rf /tmp/t2"].join("\n"),timeoutSeconds:200}));
text(await ghost_save({patient:"shop",died:"2038-01-19",until:"2106-02-06",repair:"/sandbox/repair-mariadb118",summary:"Upgraded MariaDB 10.11 to 11.8 LTS and ran its table upgrade. App code unchanged. On 2106-02-07 the database clock wraps to 1970."})); return null;
~~~~

<details><summary>Result</summary>

~~~~
repair 0
== cold start 2038-01-19
2038-01-19 08:00:00	6
== cold start 2106-02-06
2106-02-06 08:00:00	6
== cold start 2106-02-07
/sandbox/db.sh: line 10:  2481 Segmentation fault      nohup $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --character-sets-dir=$M/share/mariadb/charsets --plugin-dir=$M/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 --innodb-snapshot-isolation=OFF > /tmp/patient-db.log 2>&1
ERROR 2002 (HY000): Can't connect to local server through socket '/tmp/patient-db.sock' (2)

(took 21s)
{"ok": true, "stone": {"id": 1, "who": "shop", "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 cannot handle dates past the 32-bit limit of 2038.", "last_words": "This server doesn't support dates later than 2038", "running_words": "mariadbd got signal 11", "confirmed": "2026-12-23", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 cannot handle dates past the 32-bit limit of 2038."}, {"date": "2106-02-06", "dead": false, "last_good": "2106-02-06", "records": {"clients": "6", "invoices": "0", "recurring_invoices": "6", "payments": "0", "users": "1", "companies": "1", "total billed": "NULL"}, "last_words": null, "repair": "b9689d267813", "summary": "Upgraded MariaDB 10.11 to 11.8 LTS and ran its table upgrade. App code unchanged. On 2
[... 168 more characters]
~~~~
</details>

## The Ghost

Your billing system, Invoice Ninja, dies on **19 January 2038**. It works on the 18th; the next day the database crashes and nobody can log in. The cause is MariaDB 10.11, which can't count time past that day.

**I can change that:** in a sealed copy, I upgraded the database to MariaDB 11.8, the long-term release, and left the app's code alone. The sexton rebuilt it from scratch and confirmed it alive on **6 February 2106**, with the same record counts before and after the upgrade. In my own rehearsal, a full export of the app's data was also identical before and after.

**The next grave is 7 February 2106.** A running database slips back to 1970 and invoices lose their creation time, though the health check still passes. In my test, a database restarted that day crashed.

**What the wall stopped:** across my trips, the copy repeatedly tried to reach your mail server (`mail.fezziwig.example`) and an outside address that looks like error reporting (`sentry2.invoicing.co`). Nothing got out, and I saw only the connection attempts, not the messages.

**Your live system is unchanged, so the 2038 date still stands there.** The repair is in `/sandbox/repair-mariadb118`, but it's built for this workshop. On the real server, take a backup and do a normal MariaDB 11.8 upgrade.

**What I didn't test:**
- I visited selected dates, not every day.
- Mail delivery, PDFs, payments and heavy use are untested.
- The copy holds only 6 customers and started with no invoices, so rehearse the upgrade on a full copy of your data.
- I kept one database setting (`innodb-snapshot-isolation=OFF`) at its old behaviour. Carry it over, because I didn't test the new default.
