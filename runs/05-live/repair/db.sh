#!/bin/bash
# db.sh start|stop ; MariaDB 11.8 LTS, same socket, port and settings as the original db.sh
D=${DATA:-/sandbox/db}; S=/tmp/patient-db.sock; M=/sandbox/mariadb-11.8/usr
A="$M/bin/mariadb-admin --no-defaults -uroot -S $S"
export LD_LIBRARY_PATH=$M/lib/aarch64-linux-gnu
case $1 in
 start) [ -S $S ] && $A ping >/dev/null 2>&1 && exit 0; rm -f $S
  # innodb-snapshot-isolation=OFF keeps the 10.11 behaviour the app was running with
  nohup $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --character-sets-dir=$M/share/mariadb/charsets --plugin-dir=$M/lib/mysql/plugin --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=/tmp/patient-db.pid --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 --innodb-snapshot-isolation=OFF >/tmp/patient-db.log 2>&1 &
  for i in $(seq 150); do $A ping >/dev/null 2>&1 && exit 0; sleep 0.1; done
  tail -20 /tmp/patient-db.log; exit 1;;
 stop) $A shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;
 *) echo "usage: db.sh start|stop"; exit 2;;
esac
