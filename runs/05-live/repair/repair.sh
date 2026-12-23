#!/bin/bash
# Replace MariaDB 10.11 (32-bit TIMESTAMP, ends 2038) with MariaDB 11.8 LTS (64-bit builds reach 2106).
set -euo pipefail
export DATA=${DATA:-/sandbox/db}
M=/sandbox/mariadb-11.8
sha256sum -c SHA256SUMS
mkdir -p $M
for d in debs/*.deb; do dpkg-deb -x "$d" $M; done
# Shut the old server down cleanly if it is running.
if pgrep -x mariadbd >/dev/null; then bash /opt/patient/db.sh stop; fi
# The old server must have released the data files before the new one opens them.
for i in $(seq 120); do pgrep -x mariadbd >/dev/null || break; [ $i = 1 ] && { echo "waiting for old server:"; ps -o pid,ppid,stat,etimes,args -C mariadbd || true; }; sleep 0.5; done
if pgrep -x mariadbd >/dev/null; then echo "old server still running after 60s"; ps -o pid,ppid,stat,args -C mariadbd; exit 1; fi
install -m 755 db.sh /sandbox/db.sh
bash /sandbox/db.sh start
LD_LIBRARY_PATH=$M/usr/lib/aarch64-linux-gnu $M/usr/bin/mariadb-upgrade --no-defaults -uroot -S /tmp/patient-db.sock --force
bash /sandbox/db.sh stop
echo "MariaDB 11.8 in place, tables upgraded"
