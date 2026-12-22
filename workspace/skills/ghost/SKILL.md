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
- Don't assume the cause. Software can die, recover and die again. Leap days, year ends and certificate dates are ordinary days to it until they aren't.
- Read `stopped_at_the_wall`: it lists what the software tried to reach. Those messages would have gone to real people or companies.

## 2. Say why
- Trace the failure to its cause in the files, configuration or binaries. Name the file or component. "The database didn't start" is a symptom.
- `ghost_bury` with the date, the day before, and the cause in at most 12 plain words. The sexton rebuilds from the original image and checks before engraving. If refused, you were wrong: read why.

## 3. Change the future
- Build the repair in `/sandbox/repair-NAME/`. It must contain `repair.sh`, which is run once with that directory as its working directory, with no network, against a fresh copy of the software in `/sandbox/app` and its data in `/sandbox/db`. Put every file it needs in the directory (400 MB at most).
- If `/sandbox/db.sh` exists after the repair, the health check uses it in place of `/opt/patient/db.sh`. It must accept `start`.
- The data must survive. For `requests` the fresh copy is in `/sandbox/requests` instead. Its code and tests must stay exactly as they are. Never delete customers or invoices to make a check pass, and never change the health check or the clock.
- Fix the cause, not the symptom. Prefer what the software's own maintainers recommend.
- You can download with `curl` from deb.mariadb.org, archive.mariadb.org, mirror.mariadb.org, ports.ubuntu.com and repo.packagist.org, read-only. Nothing else is reachable. If you need another site, say so and stop.
- Test with `ghost_visit` and `repair`. Then look further: what kills it next? Narrow that down to one day too.
- `ghost_save` with the last date you have seen it alive and, if you found one, `next_death`, the day after. The sexton rebuilds, applies the repair, counts the records and checks. The new date is carved on the stone.

## 4. Report
Finish before you report: wait for downloads and trips in the foreground; if one source is slow or blocked, try another you are allowed to read. Then four or five short sentences: the date, the cause, what would have been sent to real people, what you changed, and the new date. Say what you didn't test, and claim only what was checked: matching row counts are not identical data.

Keep notes in `/sandbox/notes.md` as you go: date, what you tried, what you learned. Read it first if it exists; another night's work may be there.
