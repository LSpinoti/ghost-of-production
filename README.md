<div align="center">

# 👻 The Ghost of Production Yet to Come

**Some software already has a date it will break. This finds the date, and builds the fix.**

[▶ Watch the video (1 min)](https://www.youtube.com/watch?v=ma0VZAhrahI) · [What it found](#what-it-found) · [How it works](#how-it-works) · [Run it](#run-it)

<a href="https://www.youtube.com/watch?v=ma0VZAhrahI"><img src="docs/video.jpg" alt="Watch the video: a ghost with red lobster claws and a Santa hat holds a lantern up to a gravestone that reads JAN 19 2038"></a>

*Built with [OpenClaw](https://openclaw.ai) and [NVIDIA OpenShell](https://github.com/ai-openshell/openshell) for the [OpenClaw Challenge: Round 2](https://dev.to/challenges/openclaw-2026-12-16)*

</div>

In *A Christmas Carol*, the last ghost takes Scrooge into the future and shows him his own gravestone. This one does it to your software.

Ask the Ghost, which is OpenClaw, how long your software will live. It winds a sealed copy's clock forward, finds the exact day it breaks, and raises a gravestone. Then it repairs the copy, goes back to that day, and carves a later date.

## What it found

| Patient | Last good day | Breaks | Why | After the repair |
|---|---|---|---|---|
| Invoice Ninja v5.14.1 on Ubuntu 24.04's MariaDB 10.11 | Jan 18, 2038 | **Jan 19, 2038** | The database can't count past that day and won't start | Alive on every date checked, up to Feb 6, 2106 |
| The test suite of `psf/requests` (the tests, not the library) | Feb 16, 2027 | **Feb 17, 2027** | A test certificate expires | Alive on every date checked, up to Jan 1, 2120 |

![The same day, twice: 19 January 2038. Without the repair, the toy shop is dark and nobody can log in. With the Ghost's repair, it's business as usual.](docs/before-after.png)

![The same day, twice: 17 February 2027. Without the repair, a certificate expires and a test fails. With the Ghost's repair, the tests still pass.](docs/requests.png)

Both are real and unmodified. Nothing was planted, and the Ghost was not told what was wrong. The full record of each run is in [`runs/`](runs/): every trip, OpenShell's own log of what it blocked, the repair, and the transcript. The results above come from [`05-live`](runs/05-live/), which is the run in the demo video, and [`02-requests`](runs/02-requests/). [`04-shop-final`](runs/04-shop-final/) is an earlier run that found the same dates.

The Ghost also found a second 2038 problem that nobody asked about and that its repair doesn't fix. Invoice Ninja tracks bulk PDF printing in a table (`job_batches`) that can't store a time after January 19, 2038. I confirmed that directly in the database.

### A wider look

I also ran the tests of 52 open-source Python projects in 2027, 2030 and 2037, with no network. 36 of them could be tested that way. In 8 of the 36, at least one test that passes today fails on a later date, and did so again when I repeated it. Most are expired test certificates or data that runs out; a few may be side effects of a changed clock. These are test failures, not proof that anyone's app will break. Scripts and raw results are in [`census/`](census/).

## How it works

![Three steps. The workshop: OpenClaw reads the software and builds a repair. The future: a sealed copy with its clock wound forward, and OpenShell lets nothing out. The check: the date is tested again from scratch, and only then carved in stone.](docs/how-it-works.png)

| Where | What it is | Network |
|---|---|---|
| **The workshop** | An OpenShell sandbox where OpenClaw reads the software and builds repairs | Five package sites, read-only |
| **The future** | A new OpenShell sandbox for every trip, deleted afterwards | None |
| **The sexton** | [`host/sexton.py`](host/sexton.py), on the host. It makes the trips and checks every claim | Not sandboxed |
| **The graveyard** | A page that shows only what the sexton confirmed | Local only |

OpenClaw can't touch the future directly. It asks the sexton, with three tools: `ghost_visit`, `ghost_bury` and `ghost_save`.

1. **The future is an OpenShell sandbox.** Each trip starts from the original image. [libfaketime](https://github.com/wolfcw/libfaketime) gives the database, web server and scheduled jobs one shared clock, and the clock moves while they run.
2. **It has to be sealed.** It isn't really 2038; only the copy's clock says so. The copy doesn't know that, so it does its normal work: it tries to send emails and report errors to its maker, for real, today. Its policy allows no network, so OpenShell stops each attempt and logs the program and the address. The page draws them as letters piling up against a wall.

   ![Letters piled against a brick wall. OpenShell blocks every one, above a DENIED line from its log.](docs/live-blocked.png)

3. **The Ghost never grades its own work.** OpenClaw has no shell in the future. It can only make a claim. `sexton.py`, on the host, rebuilds the software from the original image and checks: alive today, alive the day before, dead on the day, and dead again from a cold start. A repair must survive the old date, a date halfway, and the last date claimed, with the same customers, invoices and totals. If a check fails, there is no gravestone.

"Alive" for the shop means the owner can log in, see the customers, make an invoice, read it back correctly, and run the nightly jobs. For `requests` it means every test that passes today still passes, and no code or test file was edited.

## Run it

You need Docker, [OpenShell](https://github.com/ai-openshell/openshell) 0.1.12, [OpenClaw](https://openclaw.ai) 2026.12 or later with its OpenShell plugin, Python 3 and a model API key. This was built on an Apple Silicon Mac Mini.

```bash
mkdir -p ~/ghost && cp -r host workspace ~/ghost/ && cp -r graveyard ~/ghost/page
# The patient. Invoice Ninja is downloaded from its own release page; it is not in this repo.
curl -L -o patient/in.tar.gz https://github.com/invoiceninja/invoiceninja/releases/download/v5.14.1/invoiceninja.tar.gz
docker build -t ghost/patient:1 patient
cp patient/probe.py patient/requests/patient-probe.py && docker build -t ghost/patient:2 patient/requests

# The plugin
cd plugin && npm install && npm run plugin:build && npm pack
openclaw plugins install ./openclaw-ghost-of-production-0.2.0.tgz --force --accept-capabilities
```

Then add the agent to `~/.openclaw/openclaw.json` using [`host/openclaw.example.json`](host/openclaw.example.json), restart the gateway, and:

```bash
python3 ~/ghost/page/serve.py            # the graveyard, http://127.0.0.1:8877
openclaw agent --agent ghost --message "Our billing system runs fine today. How long will it live, and can you change that?"
```

`http://127.0.0.1:8877/?replay=5` replays everything recorded so far at five times the speed.

You can also skip the agent and travel yourself: `python3 ~/ghost/host/sexton.py visit --dates 2026-12-22 2038-01-19`.

### Film it

[`demo/`](demo/) made the video. `GHOST_HOST=name demo/film-live.sh take1.mp4 2100 --go` resets the Ghost over SSH, asks the question and films OpenClaw and the page on a hidden screen. This costs money, about $1.33 for our take. Without `--go` it films one free trip. `demo/cut-live.py` cuts the take, and `demo/cast.py` draws Mr. Fezziwig and the Ghost. `demo/pictures.py` draws the pictures on this page. The music is from `tools/score.py`.

### Bring your own patient

A patient is an image layer with the software in it and a `probe.py` that takes dates and prints JSON. Copy [`patient/requests/`](patient/requests/), which is the short one, and add a line to `PATIENTS` in `host/sexton.py` and to the plugin.

## What it can't see

- It visits sampled dates, not every day, so software could die and recover in between.
- Only the software in the box ages. It can't show an outside service shutting down, a security hole, or a disk failing.
- A changed clock isn't the real future. MariaDB's crash while running may partly be an effect of libfaketime, so the gravestone quotes the message it gives on a clean start instead.
- A repair and the health check run in the same sandbox. The health check is read-only there and records are counted before and after, but this is a check on an honest agent, not proof against a hostile one.
- The health check for the shop doesn't check everything. In February 2106 a database that is already running keeps passing while giving new invoices a blank creation time. The Ghost noticed; the check didn't.
- The health check's command to stop the old database doesn't work, so a repair has to stop it itself. The Ghost found this during the filmed run.
- Ten `requests` tests already fail today inside the sealed sandbox, so they are left out. They are listed in [`patient/requests/offline.json`](patient/requests/offline.json).

## About the commit history

This was first committed as one piece. I then split it by component, and dated each commit from when its newest file was last changed. Each file appears in its final form, so early commits may not run on their own. The files added on December 23 were committed the same way.

## Credits

Written for the OpenClaw Challenge, Round 2, with Claude Code. The cover art was made with Midjourney. Uses OpenClaw, NVIDIA OpenShell, libfaketime, MariaDB, [Invoice Ninja](https://github.com/invoiceninja/invoiceninja) (Elastic License 2.0, downloaded, not included), [requests](https://github.com/psf/requests) (Apache 2.0) and the IM Fell English and IBM Plex Mono fonts (SIL Open Font License). Fezziwig Toys and its customers are made up. This repo's own code is MIT.
