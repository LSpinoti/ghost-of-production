#!/usr/bin/env bash
# Renew the test certificates. Same keys and names; the deliberately expired server certificate stays expired.
set -eu
T=/sandbox/requests/tests/certs
cp files/ca.crt $T/expired/ca/ca.crt
cp files/ca.srl $T/expired/ca/ca.srl
cp files/server.pem $T/valid/server/server.pem
cp files/client.pem $T/mtls/client/client.pem
openssl verify -CAfile $T/expired/ca/ca.crt $T/valid/server/server.pem $T/mtls/client/client.pem
