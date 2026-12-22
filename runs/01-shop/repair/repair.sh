#!/bin/bash
# Replaces MariaDB 10.11 (time ends 2038-01-19) with MariaDB 11.8 LTS and upgrades the data in place.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); H=/sandbox; M=$H/bin/mariadb-11.8; S=/tmp/patient-db.sock
export DATA=$H/db
cp -a "$H/db" "$H/db-before-upgrade"            # a way back, whatever happens
mkdir -p "$M"; tar -xzf "$HERE/mariadb-11.8.tar.gz" -C "$M"
sql(){ mariadb --no-defaults -uroot -S $S "$@"; }
count(){ for t in $(sql -Nse "select table_name from information_schema.tables where table_schema='ninja' and table_type='BASE TABLE' order by 1"); do echo "$t $(sql -Nse "select count(*) from ninja.\`$t\`")"; done; }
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
