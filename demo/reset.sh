#!/bin/bash
# Start the demo clean: keep the old graveyard under a new name, and give the Ghost a new workshop so it can't read old notes.
set -euo pipefail; export PATH=/opt/homebrew/bin:$PATH; cd ~/ghost
if openshell sandbox list | grep -q '^future-'; then echo "A trip is still running. Wait for it to finish."; exit 1; fi
[ -s graveyard/events.jsonl ] && mv graveyard "graveyard-before-demo-$(date +%m%d-%H%M%S)"
mkdir -p graveyard/repairs graveyard/wall; echo '[]' > graveyard/stones.json; : > graveyard/events.jsonl
# recreate needs the gateway stopped
tmux kill-session -t openclaw 2>/dev/null || true
for i in $(seq 20); do curl -s -o /dev/null http://127.0.0.1:18789/ || break; sleep .5; done
ok=1; openclaw sandbox recreate --agent ghost --force || ok=0
bash ~/.openclaw/start-openclaw.sh </dev/null >/dev/null 2>&1 || true
for i in $(seq 40); do curl -s -o /dev/null http://127.0.0.1:18789/ && break; sleep .5; done
curl -s -o /dev/null http://127.0.0.1:18789/ || { echo "The gateway did not come back"; exit 1; }
[ $ok = 1 ] || { echo "The workshop was NOT reset"; exit 1; }
echo "Ready for a clean run."
