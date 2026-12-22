# 2026-12-22 shop
- App: Invoice Ninja, MariaDB 10.11.14 arm64, Ubuntu 24.04. Alive 2038-01-18, dead 2038-01-19 (signal 11; later starts say no dates after 2038).
- ghost_visit returns a JSON STRING: parse it.
- deb./archive.mariadb.org redirect to blocked mirrors for 11.8.10/12.3.4.
- Repair: /sandbox/repair-mariadb118 (MariaDB 11.8.3 debs from Ubuntu questing on ports.ubuntu.com; libs fit noble). Dumps of app DB before/after identical, 1501 rows.
- After repair: cold start alive 2106-02-06, crashes 2106-02-07 (signal 11). An already-running DB passes the probe after that, but its clock wraps to 1970 and created_at is 0.
- ghost_save with next_death 2106-02-07 refused (moving clock alive, cold start dead); saved until 2106-02-06 without it.
