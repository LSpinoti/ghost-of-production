#!/bin/bash
# Follow the project's own .env.example; change only what an installer must.
A=$(dirname $1); cp $A/.env.example $1
s(){ grep -q "^$1=" "$F" && sed -i "s|^$1=.*|$1=$2|" "$F" || echo "$1=$2" >> "$F"; }
F=$1
s APP_KEY "base64:$(openssl rand -base64 32)"; s APP_URL http://localhost:8000; s DB_HOST 127.0.0.1
s MAIL_MAILER smtp; s MAIL_HOST mail.fezziwig.example; s MAIL_PORT 587; s MAIL_USERNAME shop; s MAIL_PASSWORD not-a-real-password
s MAIL_FROM_ADDRESS billing@fezziwig.example; s MAIL_FROM_NAME '"Fezziwig Toys"'; s PDF_GENERATOR snappdf
