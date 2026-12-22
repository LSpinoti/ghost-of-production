FROM python:3.13-slim
RUN apt-get update -qq && apt-get install -qq -y git faketime openssl build-essential libffi-dev libssl-dev pkg-config tzdata >/dev/null
RUN pip install -q --root-user-action=ignore virtualenv
