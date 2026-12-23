# December 23: the run in the demo video

One take, filmed from the question to the confirmed repair. OpenClaw started with a new workshop and an empty graveyard, so it couldn't read notes from earlier runs.

- **Result:** alive January 18, 2038, dead January 19, 2038. After the repair, alive on every date checked up to February 6, 2106.
- **Size:** 24 minutes, 9 trips, 715 blocked connections, $1.33.
- **The repair:** MariaDB 11.8.10 from MariaDB's own archive, plus its table upgrade. The app's code is unchanged. An export of the app's data was identical before and after in the Ghost's rehearsal.
- **Two trips with the repair don't count.** The repair script failed on a database lock (exit 1). The Ghost noticed, fixed the script and went again. The trip after that, and both of the sexton's checks, used the fixed script.
- **A bug in our health check, found by the Ghost:** in `patient/probe.py`, the command meant to stop the old database kills its own shell first, so the old database keeps running. The Ghost worked around it in its repair and left the health check alone. It isn't fixed yet.
- **The video** speeds up or cuts the waiting. Mr. Fezziwig and the Ghost are drawn on top. OpenClaw's words are from this session, reopened in a taller window.

`repair/` leaves out the MariaDB packages; `SHA256SUMS` lists them.
