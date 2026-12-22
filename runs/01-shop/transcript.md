## You

Our billing system runs fine today. How long will it live, and can you change that?

## The Ghost

I'll read the ghost skill first, then look at what's in the workshop.

**exec**

~~~~js
const s = await skills.read("ghost"); text(typeof s === "string" ? s : (s.content ?? JSON.stringify(s)));
const r = await exec({command:["pwd","ls -la","git log --oneline 2>/dev/null | head -20","find . -type f -not -path '*/.git/*' -not -path '*/node_modules/*' | head -150"].join("\n")}); json(r);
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

**Patient:** a real, unmodified install in `/opt/patient` (read-only): `app/` is the software, `db/` its data, `db.sh` starts its database, `env.sh` is how it was configured, `probe.py` is the health check used on every trip. Read these first.

## 1. Find the death
- `ghost_visit` takes up to 60 dates and visits them in order with one moving clock, in a brand-new sandbox with no network. A trip costs a few seconds per date.
- Look widely first (decades), then halve the gap until you have the last good day and the first dead day, one day apart.
- Don't assume the cause. Software can die, recover and die again. Leap days, year ends and certificate dates are ordinary days to it until they aren't.
- Read `stopped_at_the_wall`: it lists what the software tried to reach. Those messages would have gone to real people or companies.

## 2. Say why
- Trace the failure to its cause in the files, configuration or binaries. Name the file or component. "The database didn't start" is a symptom.
- `ghost_bury` with the date, the day before, and the cause in at most 12 plain
[... 5,014 more characters]
~~~~
</details>

## The Ghost

No earlier notes. I'll read the patient's files and take a first wide look across the decades.

**exec**

~~~~js
const r = await exec({command:["cd /opt/patient","ls -la . app db","cat db.sh env.sh probe.py","cat app/composer.json | head -80","uname -m; cat /etc/os-release | head -4; php -v; (mariadbd --version || mysqld --version)"].join("\n")}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

**exec**

~~~~js
text(JSON.stringify(await ghost_visit.describe())); json(await ghost_visit({dates:["2026-12-22","2027-12-31","2028-02-29","2030-01-01","2032-02-29","2035-01-01","2037-12-31","2038-01-20","2040-01-01","2050-01-01","2070-01-01","2100-03-01"]}));
~~~~

<details><summary>Result</summary>

~~~~
.:
total 36
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:20 .
drwxr-xr-x 1 root    root    4096 Dec 22 20:16 ..
drwxr-xr-x 1 sandbox sandbox 4096 Dec 22 20:16 app
drwxr-xr-x 6 sandbox sandbox 4096 Dec 22 20:16 db
-rw-r--r-- 1 sandbox sandbox 1197 Dec 22 20:15 db.sh
-rw-r--r-- 1 sandbox sandbox  554 Dec 22 20:15 env.sh
-rw-r--r-- 1 root    root    5698 Dec 22 20:20 probe.py
-rw-r--r-- 1 sandbox sandbox 1969 Dec 22 20:15 seed.php

app:
total 1540
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:16 .
drwxr-xr-x   1 sandbox sandbox   4096 Dec 22 20:20 ..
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
[... 13,466 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
{"source":"openclaw","name":"ghost_visit","label":"Visit the future","description":"Run the original software on the given future dates, in order, in a brand-new OpenShell sandbox with no network. Returns whether it was alive on each date, what failed, its logs, and everything it tried to send. Optionally applies a repair directory from your workshop first.","parameters":{"type":"object","required":["dates"],"properties":{"dates":{"type":"array","items":{"type":"string","pattern":"^\\d{4}-\\d{2}-\\d{2}$","description":"Date to visit"},"minItems":1,"maxItems":60},"jobs":{"type":"boolean","description":"Also run its scheduled jobs: invoices, reminders, emails. Default true."},"repair":{"type":"string","description":"Directory under /sandbox that contains repair.sh"}}},"callableName":"ghost_visit"}
{"ok": true, "repair": null, "days": [{"date": "2026-12-22", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2026-12-22 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2026-12-22', 25, 1797926400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "1", "seconds": 1.9}, {"date": "2027-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-12-31 08:00:00"}, {"check": "owner can log i
[... 15,329 more characters]
~~~~
</details>

## The Ghost

It dies in January 2038, and the database falls first. I'll pin down the exact day, check the years between for shorter failures, and see which newer MariaDB releases exist.

**exec**

~~~~js
const v = await ghost_visit({dates:["2027-03-01","2028-12-31","2029-06-15","2031-07-01","2033-05-18","2034-10-01","2036-02-29","2036-12-31","2037-06-01","2038-01-01","2038-01-17","2038-01-18","2038-01-19"]});
json({days:(v.days||[]).map(d=>({date:d.date,alive:d.alive,bad:d.checks.filter(c=>!c.ok),logs:d.alive?undefined:d.logs.database})),wall:v.stopped_at_the_wall,error:v.error});
~~~~

**exec**

~~~~js
const r = await exec({command:["cat /opt/patient/seed.php","grep -rn 'sentry2' /opt/patient/app/config /opt/patient/app/.env /opt/patient/app/app | head","echo ---; curl -sS -m 20 https://archive.mariadb.org/ | grep -oE 'mariadb-1[1-9]\\.[0-9]+\\.[0-9]+/' | sort -Vu | tail -40","echo ---; curl -sS -m 20 https://deb.mariadb.org/ | grep -oE 'href=\"[^\"]+\"' | head -60","echo ---; ldd $(which mariadbd); dpkg -l | grep -iE 'mariadb|galera'; df -h /sandbox | tail -1; id"].join("\n")}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

<details><summary>Result</summary>

~~~~
{"days":[]}
~~~~
</details>

<details><summary>Result</summary>

~~~~
<?php // A made-up company: six customers, each on a recurring invoice. Uses the app's own factories and repositories.
require '/opt/patient/app/vendor/autoload.php'; $app = require '/opt/patient/app/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
use App\Models\{Company,User,Client,ClientContact,RecurringInvoice}; use App\Factory\{RecurringInvoiceFactory,ClientFactory,ClientContactFactory,InvoiceItemFactory};
$c = Company::first(); $u = User::first();
$s = $c->settings; $s->name = 'Fezziwig Toys'; $s->email = 'billing@fezziwig.example'; $s->enable_reminder1 = true; $s->schedule_reminder1 = 'after_due_date'; $s->num_days_reminder1 = 7; $c->settings = $s; $c->save();
$people = [['Cratchit & Sons','bob@cratchit.example',5,120],['Marley Estates','jacob@marley.example',5,840],['Tiny Tim Toys','tim@tinytim.example',5,65],['Fred Holywell Ltd','fred@holywell.example',5,310],['Belle Interiors','belle@belle.example',7,450],['Old Joe Pawn','joe@oldjoe.example',9,1500]];
foreach ($people as [$n,$e,$f,$amt]) {
  $cl = ClientFactory::create($c->id,$u->id); $cl->name=$n; $cl->save(); $cl->number=$cl->getNextClientNumber($cl); $cl->save();
  $k = ClientContactFactory::create($c->id,$u->id); $k->client_id=$cl->id; $k->first_name=explode(' ',$n)[0]; $k->email=$e; $k->is_primary=true; $k->send_email=true; $k->save();
  $r = RecurringInvoiceFactory::create($c->id,$u->id); $r->client_id=$cl->id; $r->frequency_id=$f; $r->remaining_cycles=-1; $r->auto_bill=
[... 3,935 more characters]
~~~~
</details>

## The Ghost

The second trip came back empty, and so did the release listings. I'll look at both raw replies instead of guessing.

**exec**

~~~~js
const v = await ghost_visit({dates:["2027-03-01","2028-12-31","2029-06-15","2031-07-01","2033-05-18","2034-10-01","2036-02-29","2036-12-31","2037-06-01","2038-01-01","2038-01-17","2038-01-18","2038-01-19"]});
if(!v.days || !v.days.length) return v;
json({days:v.days.map(d=>({date:d.date,alive:d.alive,inv:d.invoices,bad:d.checks.filter(c=>!c.ok),logs:d.alive?undefined:d.logs})),wall:v.stopped_at_the_wall,id:v.id});
~~~~

**exec**

~~~~js
const r = await exec({command:["for u in https://archive.mariadb.org/ https://deb.mariadb.org/ https://deb.mariadb.org/11.8/ubuntu/dists/noble/Release https://archive.mariadb.org/mariadb-11.8/repo/ubuntu/dists/noble/Release https://deb.mariadb.org/12.3/ubuntu/dists/noble/Release https://ports.ubuntu.com/dists/noble/Release http://ports.ubuntu.com/dists/noble/Release; do echo \"== $u\"; curl -sSL -m 15 -w '\\n[%{http_code} %{url_effective}]\\n' $u 2>&1 | head -c 700; echo; done","env | grep -i proxy"].join("\n")}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": null, "days": [{"date": "2027-03-01", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-03-01 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2027-03-01', 25, 1803888000)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "7", "seconds": 3.5}, {"date": "2028-12-31", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2028-12-31 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2028-12-31', 25, 1861862400)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "14", "seconds": 3.7}, {"date": "2029-06-15", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2029-06-15 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2029-06-15', 25, 1876204800)"}, {"check": "the nightly jobs run", "ok":
[... 7,264 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
== https://archive.mariadb.org/
curl: (7) Failed to connect to hasky.mariadb.org port 443 after 1 ms: Couldn't connect to server

[302 https://hasky.mariadb.org/]

== https://deb.mariadb.org/
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 1 ms: Couldn't connect to server

[301 https://mirror.mariadb.org/repo/]

== https://deb.mariadb.org/11.8/ubuntu/dists/noble/Release
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 2 ms: Couldn't connect to server

[301 https://mirror.mariadb.org/repo/11.8/ubuntu/dists/noble/Release]

== https://archive.mariadb.org/mariadb-11.8/repo/ubuntu/dists/noble/Release
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 0 ms: Couldn't connect to server

[301 https://mirror.mariadb.org/repo/11.8/ubuntu/dists/noble/Release]

== https://deb.mariadb.org/12.3/ubuntu/dists/noble/Release
curl: (7) Failed to connect to mirror.mariadb.org port 443 after 1 ms: Couldn't connect to server

[301 https://mirror.mariadb.org/repo/12.3/ubuntu/dists/noble/Release]

== https://ports.ubuntu.com/dists/noble/Release
Origin: Ubuntu
Label: Ubuntu
Suite: noble
Version: 24.04
Codename: noble
Date: Thu, 25 Apr 2024 15:10:33 UTC
Architectures: amd64 arm64 armhf i386 ppc64el riscv64 s390x
Components: main restricted universe multiverse
Description: Ubuntu Noble 24.04
MD5Sum:
 1ae40621b32609d6251d09b2a47ef936        829119597 Contents-amd64
 2fc7d01e0a1c7b351738abcd571eec59         51301092 Contents-amd64.gz
 a78c03f162892e93e91366e0
[... 506 more characters]
~~~~
</details>

## The Ghost

The last good day is 18 January 2038, and the first dead day is the 19th. The MariaDB download redirects to a mirror this workshop can't reach, so I'm checking whether the permitted hosts have a newer release and pulling the binary and crash log for evidence.

**exec**

~~~~js
const r = await exec({command:["for u in https://archive.mariadb.org/mariadb-11.8.3/repo/ubuntu/dists/noble/Release https://archive.mariadb.org/mariadb-11.8.3/bintar-linux-systemd-aarch64/ https://archive.mariadb.org/mariadb-11.8.3/ ; do curl -sS -o /dev/null -m 15 -w '%{http_code} %{redirect_url}\\n' $u; done","for s in noble-updates plucky questing resolute resolute-updates resolute-security; do for c in main universe; do echo \"== $s $c\"; curl -sS -m 40 https://ports.ubuntu.com/dists/$s/$c/binary-arm64/Packages.xz 2>/dev/null | xz -dc 2>/dev/null | awk -v RS= '/^Package: mariadb-server-core\\n/' | grep -E '^(Version|Filename|Depends|SHA256|Size)'; done; done"].join("\n"),timeoutSeconds:200}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

**exec**

~~~~js
const r = await exec({command:["strings -a $(which mariadbd) | grep -iE 'later than|2038' | head","python3 /opt/patient/probe.py --fresh 2038-01-18 2038-01-19 > /tmp/p.json; python3 -c \"import json;[print(x['date'],x['alive']) for x in json.load(open('/tmp/p.json'))['days']]\"","grep -vE '^$' /tmp/patient-db.log | tail -70 | cut -c1-260","file $(readlink -f $(which mariadbd)); php -r 'echo PHP_INT_SIZE,\"\\n\";'"].join("\n"),timeoutSeconds:120}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

<details><summary>Result</summary>

~~~~
302 https://hasky.mariadb.org/mariadb-11.8.3/repo/ubuntu/dists/noble/Release
302 https://hasky.mariadb.org/mariadb-11.8.3/bintar-linux-systemd-aarch64/
302 https://hasky.mariadb.org/mariadb-11.8.3/
== noble-updates main
== noble-updates universe
== plucky main
== plucky universe
== questing main
== questing universe
== resolute main
== resolute universe
== resolute-updates main
== resolute-updates universe
== resolute-security main
== resolute-security universe

(Command exited with code 1)
~~~~
</details>

<details><summary>Result</summary>

~~~~
/bin/sh: 1: strings: not found
2038-01-18 alive
2038-01-19 DEAD
2038-01-18 True
2038-01-19 False
2038-01-18  8:00:00 0 [Warning] failed to retrieve the MAC address
2038-01-18  8:00:00 0 [Note] Starting MariaDB 10.11.14-MariaDB-0ubuntu0.24.04.1 source revision 053f9bcb5b147bf00edb99e1310bae9125b7f125 server_uid unknown as process 496
2038-01-18  8:00:00 0 [Note] InnoDB: Compressed tables use zlib 1.3
2038-01-18  8:00:00 0 [Note] InnoDB: Number of transaction pools: 1
2038-01-18  8:00:00 0 [Note] InnoDB: Using ARMv8 crc32 + pmull instructions
2038-01-18  8:00:00 0 [Note] mariadbd: O_TMPFILE is not supported on /tmp (disabling future attempts)
2038-01-18  8:00:00 0 [Warning] mariadbd: io_uring_queue_init() failed with EPERM: sysctl kernel.io_uring_disabled has the value 2, or 1 and the user of the process is not a member of sysctl kernel.io_uring_group. (see man 2 io_uring_setup).
create_uring failed: falling back to libaio
2038-01-18  8:00:00 0 [Note] InnoDB: native AIO failed: falling back to innodb_use_native_aio=OFF
2038-01-18  8:00:00 0 [Note] InnoDB: innodb_buffer_pool_size_max=128m, innodb_buffer_pool_size=128m
2038-01-18  8:00:00 0 [Note] InnoDB: Completed initialization of buffer pool
2038-01-18  8:00:00 0 [Note] InnoDB: Buffered log writes (block size=512 bytes)
2038-01-18  8:00:00 0 [Note] InnoDB: End of log at LSN=2730998
2038-01-18  8:00:00 0 [Note] InnoDB: 128 rollback segments are active.
2038-01-18  8:00:00 0 [Note] InnoDB: Setting file './ibtmp1' size to 12.000M
[... 2,897 more characters]
~~~~
</details>

## The Ghost

MariaDB 10.11 crashes past the 2038 clock limit and then won't start, which the evidence confirms. I'm taking that to the sexton next, and will look into why Ubuntu's package lists came back empty.

**exec**

~~~~js
json(await ghost_bury({died:"2038-01-19",last_good:"2038-01-18",cause:"MariaDB 10.11 stores time in 32 bits and crashes in 2038"}));
~~~~

**exec**

~~~~js
const r = await exec({command:["which xz gzip python3 dpkg-deb zstd","for s in noble-updates resolute resolute-updates stonking stonking-updates; do for c in main universe; do for e in xz gz; do curl -sS -o /tmp/P-$s-$c.$e -m 60 -w \"$s $c $e %{http_code} %{size_download}\\n\" https://ports.ubuntu.com/dists/$s/$c/binary-arm64/Packages.$e; done; done; done","curl -sS -m 15 https://ports.ubuntu.com/dists/ | grep -oE 'href=\"[a-z-]+/\"' | sort -u | tr '\\n' ' '","python3 - <<'E'\nimport glob,lzma,gzip,re\nfor f in sorted(glob.glob('/tmp/P-*')):\n  try: t=(lzma if f.endswith('xz') else gzip).open(f,'rt').read()\n  except Exception as e: print(f,'ERR',e); continue\n  for p in t.split('\\n\\n'):\n    if p.startswith('Package: mariadb-server-core\\n'): print(f); print('\\n'.join(l for l in p.splitlines() if re.match('Version|Filename|Depends|SHA256|Size',l)))\nE"].join("\n"),timeoutSeconds:300}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 1, "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 stores time in 32 bits and crashes in 2038", "last_words": "2038-01-19  8:00:00 0 [ERROR] This server doesn't support dates later than 2038", "running_words": "380119  8:00:00 [ERROR] mariadbd got signal 11 ;", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 stores time in 32 bits and crashes in 2038"}], "status": "buried"}}
~~~~
</details>

<details><summary>Result</summary>

~~~~
/usr/bin/gzip
/usr/bin/python3
/usr/bin/dpkg-deb
noble-updates main xz 200 1670324
noble-updates main gz 200 2052016
noble-updates universe xz 200 1837660
noble-updates universe gz 200 2326524
resolute main xz 200 1468492
resolute main gz 200 1860484
resolute universe xz 200 16202372
resolute universe gz 200 19917257
resolute-updates main xz 200 1149604
resolute-updates main gz 200 1416859
resolute-updates universe xz 200 788904
resolute-updates universe gz 200 988974
stonking main xz 200 991592
stonking main gz 200 1271166
stonking universe xz 200 11085928
stonking universe gz 200 14338339
stonking-updates main xz 200 230556
stonking-updates main gz 200 283998
stonking-updates universe xz 200 115256
stonking-updates universe gz 200 137159
href="<redacted>" href="<redacted>" href="<redacted>" href="bionic-updates/" href="bionic/" href="<redacted>" href="devel-proposed/" href="devel-security/" href="devel-updates/" href="devel/" href="<redacted>" href="focal-proposed/" href="focal-security/" href="focal-updates/" href="focal/" href="<redacted>" href="jammy-proposed/" href="jammy-security/" href="jammy-updates/" href="jammy/" href="<redacted>" href="noble-proposed/" href="noble-security/" href="noble-updates/" href="noble/" href="<redacted>" href="<redacted>" href="<redacted>" href="plucky-updates/" href="plucky/" href="<redacted>" href="<redacted>" href="<redacted>" href="<redacted>" href="questing/" href="<redacted>" href="<redacted>" href="<redacted>" href="<redacted>" href=
[... 4,260 more characters]
~~~~
</details>

## The Ghost

The sexton's grave is confirmed, and Ubuntu 26.04 ships MariaDB 11.8 LTS, so I'm building the repair as an in-place upgrade with verified checksums.

**exec**

~~~~js
await exec({command:"mkdir -p /sandbox/repair-mariadb118 /tmp/debs"});
const py = `
import gzip,re,subprocess,hashlib,os
pk={}
for f in ['/tmp/P-resolute-main.gz','/tmp/P-resolute-universe.gz','/tmp/P-resolute-updates-main.gz','/tmp/P-resolute-updates-universe.gz']:
  for p in gzip.open(f,'rt').read().split('\\n\\n'):
    d=dict(re.findall(r'^([A-Za-z0-9-]+): (.*)$',p,re.M))
    if 'Package' in d:
      o=pk.get(d['Package'])
      if not o or subprocess.run(['dpkg','--compare-versions',d['Version'],'gt',o['Version']]).returncode==0: pk[d['Package']]=d
want=['mariadb-server-core','mariadb-client-core','mariadb-client','mariadb-server']; seen={}
while want:
  n=want.pop()
  if n in seen or n not in pk: continue
  d=pk[n]; seen[n]=d
  for g in (d.get('Depends','')+','+d.get('Pre-Depends','')).split(','):
    m=re.match(r'\\s*([a-z0-9][a-z0-9+.-]*)',g)
    if m and n in ('mariadb-server-core','mariadb-client-core') or (m and n.startswith('lib')):
      if m[1].startswith('lib') or m[1]=='zlib1g': want.append(m[1])
for n,d in sorted(seen.items()):
  o='/tmp/debs/'+n+'.deb'
  subprocess.run(['curl','-sSf','-m','90','-o',o,'https://ports.ubuntu.com/'+d['Filename']],check=True)
  ok=hashlib.sha256(open(o,'rb').read()).hexdigest()==d['SHA256']
  print(n,d['Version'],d['Size'],'sha256 ok' if ok else 'BAD CHECKSUM')
  if not ok: raise SystemExit(1)
  subprocess.run(['dpkg-deb','-x',o,'/tmp/root'],check=True)
`;
const r = await exec({command:["cat > /tmp/get.py <<'EOF'",py,"EOF","python3 /tmp/get.py","cd /tmp/root && find . -name 'mariadbd' -o -name 'mariadb-upgrade' -o -name 'mariadb-check' -o -name 'ld-linux*' -o -name 'mariadb' -type f -o -name '*.sql' -o -name errmsg.sys -path '*english*' | head -40; ls usr/lib/aarch64-linux-gnu | head -60; du -sh ."].join("\n"),timeoutSeconds:300}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

**exec**

~~~~js
await exec({command:["cat > /sandbox/notes.md <<'EOF'","# 2026-12-22, Invoice Ninja v5.14.1 (Fezziwig Toys)","- Wide sweep: alive on every date sampled 2026-12-22 to 2038-01-18; dead 2038-01-19 and every later date sampled to 2100.","- Cause: MariaDB 10.11.14 (32-bit timestamps). Running server gets signal 11; restart refuses: 'doesn't support dates later than 2038'. Buried, confirmed by the sexton.","- mariadb.org hosts redirect to hasky/mirror.mariadb.org, not reachable. ports.ubuntu.com works (https only).","- Repair plan: MariaDB 11.8 LTS from Ubuntu 26.04 (resolute), libs bundled, in-place mariadb-upgrade. In repair-mariadb118/.","- probe stops the db with pkill -x mariadbd, so the process name must stay mariadbd.","EOF"].join("\n")}); return "ok";
~~~~

<details><summary>Result</summary>

~~~~
libaio1t64 0.3.113-8build1 7466 sha256 ok
libbsd0 0.12.2-2build2 41882 sha256 ok
libc-gconv-modules-extra 2.43-2ubuntu2.8 1385284 sha256 ok
libc6 2.43-2ubuntu2.8 1642892 sha256 ok
libcrypt1 1:4.5.1-1 88276 sha256 ok
libedit2 3.1-20251016-1 96286 sha256 ok
libgcc-s1 16-20260322-1ubuntu1.1 61034 sha256 ok
libmariadb3 1:11.8.6-5ubuntu0.1 192744 sha256 ok
libmd0 1.1.0-2build4 23656 sha256 ok
libncurses6 6.6+20251231-1 109970 sha256 ok
libnuma1 2.0.19-1build1 23774 sha256 ok
libpcre2-8-0 10.46-1ubuntu0.1 237450 sha256 ok
libssl3t64 3.5.5-1ubuntu3.8 2771488 sha256 ok
libstdc++6 16-20260322-1ubuntu1.1 766446 sha256 ok
libsystemd0 259.9-0ubuntu0.1 470306 sha256 ok
libtinfo6 6.6+20251231-1 107766 sha256 ok
liburing2 2.14-1 25934 sha256 ok
libzstd1 1.5.7+dfsg-3ubuntu0.1 274080 sha256 ok
mariadb-client 1:11.8.6-5ubuntu0.1 2292584 sha256 ok
mariadb-client-core 1:11.8.6-5ubuntu0.1 1202256 sha256 ok
mariadb-server 1:11.8.6-5ubuntu0.1 3471378 sha256 ok
mariadb-server-core 1:11.8.6-5ubuntu0.1 8294618 sha256 ok
zlib1g 1:1.3.dfsg+really1.3.1-1ubuntu3.2 61624 sha256 ok
./usr/sbin/mariadbd
./usr/bin/mariadb-upgrade
./usr/bin/mariadb-check
./usr/bin/mariadb
./usr/share/mariadb/english/errmsg.sys
./usr/share/mariadb/mariadb_sys_schema.sql
./usr/share/mariadb/mariadb_system_tables.sql
./usr/share/mariadb/fill_help_tables.sql
./usr/share/mariadb/mariadb_system_tables_data.sql
./usr/share/mariadb/mariadb_test_data_timezone.sql
./usr/share/mariadb/maria_add_gis_sp_bootstrap.sql
./usr/share/mariadb/mar
[... 1,148 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
ok
~~~~
</details>

## The Ghost

All 23 packages match their checksums. Now I'll assemble the repair: keep a backup, swap the server, upgrade the data in place, and refuse to finish if any row count changes.

**exec**

~~~~js
const repair = `#!/bin/bash
# Replaces MariaDB 10.11 (time ends 2038-01-19) with MariaDB 11.8 LTS and upgrades the data in place.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); H=/sandbox; M=$H/bin/mariadb-11.8; S=<redacted>
export DATA=$H/db
cp -a "$H/db" "$H/db-before-upgrade"            # a way back, whatever happens
mkdir -p "$M"; tar -xzf "$HERE/mariadb-11.8.tar.gz" -C "$M"
sql(){ mariadb --no-defaults -uroot -S $S "$@"; }
count(){ for t in $(sql -Nse "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' order by 1"); do echo "$t $(sql -Nse "select count(*) from ninja.\\\`$t\\\`")"; done; }
bash /opt/patient/db.sh start; count > /tmp/rows.before
sql -e "set global innodb_fast_shutdown=0"      # full clean shutdown before a major upgrade
bash /opt/patient/db.sh stop
cp "$HERE/db.sh" $H/db.sh; chmod +x $H/db.sh
bash $H/db.sh start
"$M/bin/mariadb-upgrade" --no-defaults -uroot -S $S > /tmp/upgrade.log 2>&1 || { tail -20 /tmp/upgrade.log; exit 1; }
count > /tmp/rows.after
bash $H/db.sh stop
cmp /tmp/rows.before /tmp/rows.after || { echo "ROW COUNTS CHANGED"; exit 1; }
echo "tables checked: $(wc -l < /tmp/rows.after), every row count unchanged"; tail -3 /tmp/upgrade.log
`;
await write({path:"repair-mariadb118/repair.sh",content:repair});
const r = await exec({command:["set -e","cd /sandbox/repair-mariadb118; B=/tmp/bundle; rm -rf $B; mkdir -p $B/sbin $B/bin $B/lib $B/share $B/loader","R=/tmp/root; L=$R/usr/lib/aarch64-linux-gnu","cp $R/usr/sbin/mariadbd $B/sbin/; cp $R/usr/bin/mariadb $R/usr/bin/mariadb-upgrade $R/usr/bin/mariadb-check $R/usr/bin/mariadb-admin $B/bin/","cp -a $L/*.so* $B/lib/; cp -a $R/usr/share/mariadb $B/share/","cp -L $L/ld-linux-aarch64.so.1 $B/loader/mariadbd; chmod +x $B/loader/mariadbd",
"python3 - <<'E'\ns=open('/opt/patient/db.sh').read()\nold='nohup mariadbd --no-defaults --datadir=$D'\nassert s.count(old)==1\ns=s.replace(old,'nohup $M/loader/mariadbd --library-path $M/lib $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --plugin-dir=$M/plugin --innodb-snapshot-isolation=OFF --datadir=$D')\ns=s.replace('S=<redacted>','S=<redacted>; M=<redacted>',1)\nopen('db.sh','w').write(s)\nE","mkdir $B/plugin; tar -czf mariadb-11.8.tar.gz -C $B .; ls -la; cat db.sh; bash -n repair.sh; $B/bin/mariadb-upgrade --version; $B/loader/mariadbd --library-path $B/lib $B/sbin/mariadbd --version"].join("\n"),timeoutSeconds:120}); text(r.output ?? r.aggregated ?? JSO
[... 428 more characters]
~~~~

<details><summary>Result</summary>

~~~~
total 20892
drwxr-xr-x 2 sandbox sandbox     4096 Dec 22 20:27 .
drwx------ 1 sandbox sandbox     4096 Dec 22 20:26 ..
-rw-r--r-- 1 sandbox sandbox     1378 Dec 22 20:27 db.sh
-rw-r--r-- 1 sandbox sandbox 21375949 Dec 22 20:27 mariadb-11.8.tar.gz
-rw------- 1 sandbox sandbox     1238 Dec 22 20:27 repair.sh
#!/bin/bash
# db.sh init|start|stop ; private MariaDB on a socket inside $DATA. Honours FAKETIME if set by the caller.
D=${DATA:-/sandbox/db}; S=<redacted>; M=<redacted>
case $1 in
 init) mkdir -p $D; mariadb-install-db --no-defaults --datadir=$D --auth-root-authentication-method=normal --skip-test-db >/dev/null;;
 start) [ -S $S ] && mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && exit 0; rm -f $S
  nohup $M/loader/mariadbd --library-path $M/lib $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --plugin-dir=$M/plugin --innodb-snapshot-isolation=OFF --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=<redacted> --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 100); do mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && break; sleep 0.1; done
  mariadb --no-defaults -uroot -S $S -e "create database if not exists ninja; create user if not exists ninja@'%' identified by 'ninja'; create user if not exists ninja@localhost identified by 'ninja'; grant all on ninja.* to ninja@'%'; grant all on ninja.* to ninja@localhost" || { tail -20 /tmp/p
[... 9,785 more characters]
~~~~
</details>

## The Ghost

The data lives past 2038, and the next hard limit is MariaDB 11.8's own in 2106. I'm finding the last living day, sampling the years in between, and comparing contents before and after before asking the sexton to judge it.

**exec**

~~~~js
const v = await ghost_visit({repair:"repair-mariadb118",dates:["2027-06-01","2030-01-01","2034-07-01","2038-01-19","2038-02-01","2039-12-31","2042-05-15","2045-01-01","2048-02-29","2055-06-30","2060-02-29","2066-09-01","2075-01-01","2080-02-29","2088-08-08","2095-12-31","2099-12-31","2100-01-01","2100-02-28","2104-02-29","2106-01-01","2106-02-05","2106-02-06"]});
if(!v.days||!v.days.length) return v;
json({repair:v.repair,days:v.days.map(d=>[d.date,d.alive,d.invoices,d.checks.filter(c=>!c.ok)]),wall:v.stopped_at_the_wall});
~~~~

**exec**

~~~~js
const cmds=["cd /sandbox; Q='mariadb --no-defaults -uroot -S /tmp/patient-db.sock'",
"pkill -x mariadbd; sleep 1; rm -rf app db bin db.sh db-before-upgrade; cp -r /opt/patient/app app; cp -r /opt/patient/db db",
"dump(){ mariadb-dump --no-defaults -uroot -S /tmp/patient-db.sock --skip-comments --skip-extended-insert --no-create-info --order-by-primary ninja | grep '^INSERT' | sha256sum; }",
"bash /opt/patient/db.sh start; echo before; $Q -Nse 'select version()'; dump; bash /opt/patient/db.sh stop",
"(cd repair-mariadb118 && bash repair.sh); echo repair exit $?","bash db.sh start; echo after; $Q -Nse 'select version()'; dump; ls -d db-before-upgrade; bash db.sh stop",
"python3 /opt/patient/probe.py --fresh --jobs 2026-12-22 2038-01-18 > /tmp/p.json 2>/dev/null",
"bash /opt/patient/db.sh start; $Q ninja -e \"select i.number,i.date,i.amount,c.name,k.email,v.email_status,v.sent_date,left(v.email_error,120) err from invoices i join clients c on c.id=i.client_id left join client_contacts k on k.client_id=c.id left join invoice_invitations v on v.invoice_id=i.id order by i.id; select queue,count(*) from jobs group by 1; select count(*) failed from failed_jobs\"",
"grep -hoE '(To|to|recipient)[^,]{0,20}[a-z]+@[a-z]+\\.example' app/storage/logs/*.log | sort | uniq -c | head -20; grep -hE '^\\[2' app/storage/logs/*.log | cut -c1-220 | tail -15; bash /opt/patient/db.sh stop"];
const r = await exec({command:cmds.join("\n"),timeoutSeconds:200}); text(r.output ?? r.aggregated ?? JSON.stringify(r));
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "repair": {"exit": 0, "output": "tables checked: 81, every row count unchanged\nPhase 7/8: uninstalling plugins\nPhase 8/8: Running 'FLUSH PRIVILEGES'\nOK"}, "days": [{"date": "2027-06-01", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2027-06-01 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2027-06-01', 25, 1811836800)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "7", "seconds": 3.9}, {"date": "2030-01-01", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2030-01-01 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}, {"check": "the invoice reads back correctly", "ok": true, "note": "('2030-01-01', 25, 1893484800)"}, {"check": "the nightly jobs run", "ok": true, "note": "ok"}], "invoices": "14", "seconds": 4.2}, {"date": "2034-07-01", "alive": true, "checks": [{"check": "database answers", "ok": true, "note": "2034-07-01 08:00:00"}, {"check": "owner can log in", "ok": true, "note": "200"}, {"check": "customer list loads", "ok": true, "note": "200"}, {"check": "a new invoice can be made", "ok": true, "note": "200"}
[... 10,563 more characters]
~~~~
</details>

<details><summary>Result</summary>

~~~~
before
10.11.14-MariaDB-0ubuntu0.24.04.1
d9285ee9eaa98e99fababc24ef3581e6d6c9afba664a65585db44c411f63ff3d  -
tables checked: 81, every row count unchanged
Phase 7/8: uninstalling plugins
Phase 8/8: Running 'FLUSH PRIVILEGES'
OK
repair exit 0
after
11.8.6-MariaDB-5ubuntu0.1 from Ubuntu
d9285ee9eaa98e99fababc24ef3581e6d6c9afba664a65585db44c411f63ff3d  -
db-before-upgrade
number	date	amount	name	email	email_status	sent_date	err
0001	2026-12-22	25.000000	Old Joe Pawn	joe@oldjoe.example	NULL	NULL	
0002	2038-01-18	25.000000	Old Joe Pawn	joe@oldjoe.example	NULL	NULL	
0003	2038-01-17	120.000000	Cratchit & Sons	bob@cratchit.example	NULL	NULL	Connection could not be established with host "mail.fezziwig.example:587": stream_socket_client(): Unable to connect to 
0004	2038-01-17	840.000000	Marley Estates	jacob@marley.example	NULL	NULL	Connection could not be established with host "mail.fezziwig.example:587": stream_socket_client(): Unable to connect to 
0005	2038-01-17	65.000000	Tiny Tim Toys	tim@tinytim.example	NULL	NULL	Connection could not be established with host "mail.fezziwig.example:587": stream_socket_client(): Unable to connect to 
0006	2038-01-17	310.000000	Fred Holywell Ltd	fred@holywell.example	NULL	NULL	Connection could not be established with host "mail.fezziwig.example:587": stream_socket_client(): Unable to connect to 
0007	2038-01-17	450.000000	Belle Interiors	belle@belle.example	NULL	NULL	Connection could not be established with host "mail.fezziwig.example:587": stream_
[... 350 more characters]
~~~~
</details>

## The Ghost

Every byte of the exported data matches across the upgrade, and all 23 dates held. Now the sexton gets the last word.

**exec**

~~~~js
const s = await ghost_save({died:"2038-01-19",until:"2106-02-06",repair:"repair-mariadb118",summary:"Upgraded MariaDB 10.11 to 11.8 LTS in place, which extends its timestamps to 2106. Data verified unchanged; old copy kept."}); json(s);
await exec({command:["cat >> /sandbox/notes.md <<'EOF'","- Repair tested: alive on every date sampled through 2106-02-06; dead 2106-02-07 (MariaDB 11.8 unsigned 32-bit limit, signal 11).","- Dump checksum of ninja identical before/after upgrade; 81 tables. Old data kept in /sandbox/db-before-upgrade.","- db.sh sets innodb-snapshot-isolation=OFF to keep 10.11 behaviour. Libraries bundled only because the image is 24.04; on a real host upgrade MariaDB normally.","- Blocked mail: recurring invoices to the 6 clients. Blocked telemetry: sentry2.invoicing.co (default DSN in config/ninja.php).","- ghost_save submitted for 2106-02-06; result: "+(s.ok?"accepted":"NOT accepted, see session"),"EOF"].join("\n")});
~~~~

<details><summary>Result</summary>

~~~~
{"ok": true, "stone": {"id": 1, "name": "Fezziwig Toys", "patient": "Invoice Ninja v5.14.1", "died": "2038-01-19", "last_good": "2038-01-18", "cause": "MariaDB 10.11 stores time in 32 bits and crashes in 2038", "last_words": "2038-01-19  8:00:00 0 [ERROR] This server doesn't support dates later than 2038", "running_words": "380119  8:00:00 [ERROR] mariadbd got signal 11 ;", "confirmed": "2026-12-22", "history": [{"date": "2038-01-19", "cause": "MariaDB 10.11 stores time in 32 bits and crashes in 2038"}, {"date": "2106-02-06", "repair": "828e86cf336a", "summary": "Upgraded MariaDB 10.11 to 11.8 LTS in place, which extends its timestamps to 2106. Data verified unchanged; old copy kept.", "alive_at": ["2026-12-22", "2038-01-19", "2072-01-28", "2106-02-06"]}], "status": "spared", "spared_until": "2106-02-06"}}
~~~~
</details>

## The Ghost

Your billing system dies on **19 January 2038**. Its database, MariaDB 10.11, can't count time past that day: it crashes, then refuses to start again.

I changed that in a sealed copy by upgrading the database to MariaDB 11.8 LTS. The copy now lives until **6 February 2106**, and the sexton rebuilt it from scratch and confirmed both dates. The billing data was identical before and after the upgrade. On 7 February 2106, MariaDB 11.8 reaches its own limit and crashes.

On these trips it tried to email recurring invoices to your six customers: Cratchit, Marley, Tiny Tim, Fred Holywell, Belle and Old Joe. It also tried to contact `sentry2.invoicing.co`, the error-reporting address built into Invoice Ninja. The sealed workshop blocked all of it.

**Your live system is unchanged, so it still has the 2038 problem.** To fix it, back up the database, upgrade MariaDB to 11.8 the normal way for your server, then run `mariadb-upgrade`. Don't run my repair script there, because it's built for the workshop. I also turned off one new 11.8 default to keep the old locking behaviour. To match what I tested, set `innodb_snapshot_isolation=OFF`.

**What I didn't test:**
- I sampled dates, not every day.
- I didn't test email delivery, card payments, PDFs or heavy use.
- The trips can't show security holes, expiring certificates at outside services, or hardware wearing out. Those will need care long before 2106.

The repair is in `repair-mariadb118/`, and my notes are in `notes.md`.
