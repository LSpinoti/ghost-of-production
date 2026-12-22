#!/bin/bash
# Upgrade the shop's database engine from MariaDB 10.11 to 11.8 (64-bit builds store timestamps up to 2106).
set -euo pipefail
R=$PWD; B=/sandbox/bin; S=/tmp/patient-db.sock; D=/sandbox/db; T=$(mktemp -d)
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
