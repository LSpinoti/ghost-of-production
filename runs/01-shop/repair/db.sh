#!/bin/bash
# db.sh init|start|stop ; private MariaDB on a socket inside $DATA. Honours FAKETIME if set by the caller.
D=${DATA:-/sandbox/db}; S=/tmp/patient-db.sock; M=/sandbox/bin/mariadb-11.8
case $1 in
 init) mkdir -p $D; mariadb-install-db --no-defaults --datadir=$D --auth-root-authentication-method=normal --skip-test-db >/dev/null;;
 start) [ -S $S ] && mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && exit 0; rm -f $S
  nohup $M/loader/mariadbd --library-path $M/lib $M/sbin/mariadbd --no-defaults --basedir=$M --lc-messages-dir=$M/share/mariadb --plugin-dir=$M/plugin --innodb-snapshot-isolation=OFF --datadir=$D --socket=$S --port=3306 --bind-address=127.0.0.1 --pid-file=/tmp/patient-db.pid --innodb-buffer-pool-size=128M --innodb-flush-log-at-trx-commit=0 >/tmp/patient-db.log 2>&1 &
  for i in $(seq 100); do mariadb-admin --no-defaults -uroot -S $S ping >/dev/null 2>&1 && break; sleep 0.1; done
  mariadb --no-defaults -uroot -S $S -e "create database if not exists ninja; create user if not exists ninja@'%' identified by 'ninja'; create user if not exists ninja@localhost identified by 'ninja'; grant all on ninja.* to ninja@'%'; grant all on ninja.* to ninja@localhost" || { tail -20 /tmp/patient-db.log; exit 1; };;
 stop) mariadb-admin --no-defaults -uroot -S $S shutdown; for i in $(seq 100); do [ -S $S ] || break; sleep 0.1; done;;
esac
