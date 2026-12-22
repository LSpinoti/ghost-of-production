# The patient: a real, unmodified Invoice Ninja v5.14.1 install for a made-up toy company.
FROM docker.io/library/buildpack-deps:24.04-curl
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update -qq && apt-get install -y -qq python3 python3-venv git faketime openssl procps jq unzip mariadb-server mariadb-client \
  php8.3-cli php8.3-mysql php8.3-sqlite3 php8.3-gd php8.3-intl php8.3-zip php8.3-bcmath php8.3-mbstring php8.3-curl php8.3-soap php8.3-gmp php8.3-xml php8.3-imap php8.3-opcache >/dev/null
RUN useradd -m -u 1500 sandbox && mkdir -p /sandbox /opt/patient && chown sandbox:sandbox /sandbox /opt/patient
COPY --chown=sandbox:sandbox in.tar.gz /tmp/in.tar.gz
USER sandbox
RUN mkdir -p /opt/patient/app && tar xzf /tmp/in.tar.gz -C /opt/patient/app
COPY --chown=sandbox:sandbox db.sh env.sh seed.php /opt/patient/
RUN cd /opt/patient && bash env.sh app/.env && DATA=/opt/patient/db bash db.sh init && DATA=/opt/patient/db bash db.sh start && cd app \
 && php artisan migrate --seed --force > /tmp/migrate.log 2>&1 || { tail -30 /tmp/migrate.log; exit 1; }; \
 DATA=/opt/patient/db bash /opt/patient/db.sh start; cd /opt/patient/app && php artisan ninja:create-account --email=ebenezer@fezziwig.example --password=humbug-humbug 2>&1 | tail -3 && php /opt/patient/seed.php \
 && DATA=/opt/patient/db bash /opt/patient/db.sh stop && rm -rf bootstrap/cache/*.php storage/logs/*.log
USER root
RUN rm -f /tmp/in.tar.gz
COPY probe.py /opt/patient/probe.py
USER sandbox
WORKDIR /sandbox
