#!/bin/bash
# Film the live demo on a hidden screen here, while OpenClaw and OpenShell run on the Mac.
# The film is two screens side by side, 1920x1080 each: OpenClaw on the left, the page on the right. cut-live.py picks from them.
# film-live.sh OUT.mp4 SECONDS [--go]     --go resets the Ghost and asks the real question (costs money). Without it: one free trip, no model.
set -uo pipefail; OUT=$(realpath -m "$1"); SEC=$2; GO=${3:-}; H=$(cd "$(dirname "$0")"&&pwd); M=${GHOST_HOST:?set GHOST_HOST to the ssh name of the machine running OpenClaw}; T=$(mktemp -d); P=()
clean(){ kill "${P[@]}" 2>/dev/null; wait 2>/dev/null; rm -rf "$T"; }; trap clean EXIT
export DISPLAY=:77 QT_QPA_PLATFORM=xcb XDG_CONFIG_HOME=$T/cfg XDG_DATA_HOME=$T/data; unset WAYLAND_DISPLAY; mkdir -p "$T/cfg" "$T/data/konsole"
cat > "$T/data/konsole/Ghost.colorscheme" <<'C'
[General]
Description=Ghost
Opacity=1
[Background]
Color=12,18,26
[BackgroundIntense]
Color=12,18,26
[Foreground]
Color=243,240,230
[ForegroundIntense]
Color=255,255,255
Bold=true
C
printf '[General]\nName=Ghost\nParent=FALLBACK/\n[Appearance]\nColorScheme=Ghost\nFont=IBM Plex Mono,20\n[Scrolling]\nScrollBarPosition=2\n' > "$T/data/konsole/Ghost.profile"
for f in "$T/cfg/konsolerc" "$T/data/konsole/konsolestaterc"; do printf '[MainWindow][Toolbar mainToolBar]\nHidden=true\n[MainWindow][Toolbar sessionToolbar]\nHidden=true\n' > "$f"; done
Xvfb :77 -screen 0 3840x1080x24 -nocursor >/dev/null 2>&1 & P+=($!)
ssh -N -L 8878:127.0.0.1:8877 $M 2>/dev/null & P+=($!); sleep 1.5
web(){ chromium --user-data-dir="$T/$1" --ozone-platform=x11 --no-first-run --no-default-browser-check --allow-file-access-from-files --hide-scrollbars --app="$2" --window-position=$3 --window-size=$4 >/dev/null 2>&1 & P+=($!); }
term(){ konsole --separate --hide-menubar --hide-toolbars --hide-tabbar --notransparency --profile Ghost -p "LocalTabTitleFormat=$1" -e ssh -t $M "$2" >/dev/null 2>&1 & P+=($!); }
place(){ local w; for i in $(seq 40); do w=$(xdotool search --onlyvisible --pid $1 2>/dev/null | tail -1); [ -n "$w" ] && break; sleep .2; done; xdotool windowsize $w $4 $5 windowmove $w $2 $3; }
web bg "file://$H/stage.html" 0,0 1920,1080; sleep 2
ssh -T $M 'bash ~/ghost/demo/reset.sh' </dev/null || exit 1
web page "http://127.0.0.1:8878/?clean" 1920,0 1920,1080
K="agent:ghost:demo-$(date +%H%M%S)"; Q="Our billing system runs fine today. How long will it live, and can you change that?"
A="export PATH=/opt/homebrew/bin:\$PATH; clear; openclaw tui --session $K"; [ "$GO" = --go ] && A="$A --message '$Q'"
ffmpeg -v error -y -f x11grab -draw_mouse 0 -framerate 30 -video_size 3840x1080 -i :77 -t "$SEC" -c:v libx264 -preset ultrafast -crf 16 -pix_fmt yuv420p "$OUT" & F=$!
term OpenClaw "$A"; place $! 120 134 1680 850
[ "$GO" = --go ] || ssh -T $M 'python3 ~/ghost/host/sexton.py visit --jobs --dates 2030-01-01 2038-01-18 2038-01-19 >/dev/null' </dev/null & 
# stop a minute after the repair is confirmed, or at SECONDS
[ "$GO" = --go ] && { ( while kill -0 $F 2>/dev/null; do sleep 10; ssh -T $M 'grep -q "\"kind\": \"spared\"" ~/ghost/graveyard/events.jsonl' </dev/null && { sleep 75; kill -INT $F; break; }; done ) & }
date +%s.%N > "${OUT%.mp4}.start"; wait $F; echo "filmed $OUT"
