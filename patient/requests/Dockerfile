# Adds a second patient: the test suite of psf/requests, unmodified, at one pinned commit.
FROM ghost/patient:1
USER root
RUN mkdir -p /opt/requests && chown sandbox:sandbox /opt/requests
USER sandbox
RUN cd /opt/requests && git clone -q https://github.com/psf/requests src && cd src && git checkout -q 76dfda3dbbe33933fa68700320ad889a3b97aa6a \
 && python3 -m venv /opt/requests/venv && /opt/requests/venv/bin/pip install -q -e '.[socks]' -r requirements-dev.txt pytest-timeout pytest-xdist
USER root
COPY patient-probe.py /opt/patient/probe.py
COPY probe.py offline.json /opt/requests/
USER sandbox
WORKDIR /sandbox
