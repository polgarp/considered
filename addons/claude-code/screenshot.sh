#!/bin/bash
# Render an HTML file to PNG with headless Chrome. The only shell command clean runs may use,
# so it refuses anything outside the run's working directory ($PWD).
#   screenshot.sh <file.html> <width> <out.png> [height]   (height defaults to 1400)
set -euo pipefail
[ $# -eq 3 ] || [ $# -eq 4 ] || { echo "usage: screenshot.sh <file.html> <width> <out.png> [height]" >&2; exit 2; }
height="${4:-1400}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CHROME" ] || { echo "no Chrome at $CHROME (set CHROME)" >&2; exit 2; }

root="$(pwd -P)"
inside() {  # inside <path>: resolved path must sit under $root
  local dir; dir="$(cd "$(dirname "$1")" 2>/dev/null && pwd -P)" || return 1
  case "$dir/" in "$root"/*) return 0 ;; *) return 1 ;; esac
}
[[ "$1" == *.html ]] && [ -f "$1" ] && inside "$1" || { echo "input must be an existing .html inside $root" >&2; exit 2; }
[[ "$3" == *.png ]] && inside "$3" || { echo "output must be a .png inside $root" >&2; exit 2; }
[[ "$2" =~ ^[0-9]{3,4}$ ]] || { echo "width must be 3-4 digits" >&2; exit 2; }
[[ "$height" =~ ^[0-9]{3,4}$ ]] || { echo "height must be 3-4 digits" >&2; exit 2; }

out="$(cd "$(dirname "$3")" && pwd -P)/$(basename "$3")"
server=""; profile="$(mktemp -d)"; site="$(mktemp -d)"
trap 'kill $server 2>/dev/null || true; rm -rf "$profile" "$site"' EXIT
# Serve a fresh copy of just the cut (test cuts are self-contained by spec): no symlinks,
# no siblings, nothing else on disk is reachable. Only this exact origin and web fonts
# bypass the dead proxy; <-loopback> removes Chrome's implicit localhost bypass.
cp "$1" "$site/cut.html"
# Headless Chrome won't lay out narrower than ~500px, so narrow widths render inside an
# iframe of exactly that width on a grey page (the screenshot is wider; the frame is on the left).
page="cut.html"; win="$2"
if [ "$2" -lt 520 ]; then
  printf '<!doctype html><body style="margin:0;background:#8a8a8a"><iframe src="cut.html" style="border:0;background:#fff;width:%spx;height:%spx;display:block"></iframe></body>' "$2" "$height" > "$site/frame.html"
  page="frame.html"; win=520
fi
# A free port can be taken between picking and binding it (parallel runs), so prove the
# server answering is ours: it must serve this run's one-off token before Chrome starts.
token="$(python3 -I -c 'import secrets;print(secrets.token_hex(16))')"
printf '%s' "$token" > "$site/ready.txt"
for _ in 1 2 3; do
  port="$(python3 -I -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1])')"
  python3 -I -m http.server "$port" --bind 127.0.0.1 --directory "$site" >/dev/null 2>&1 &
  server=$!
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    [ "$(curl -s --noproxy '*' --max-time 1 "http://127.0.0.1:$port/ready.txt" 2>/dev/null)" = "$token" ] && break 2
    kill -0 "$server" 2>/dev/null || break
    sleep 0.2
  done
  kill "$server" 2>/dev/null || true; server=""
done
[ -n "$server" ] || { echo "could not start a local server for the cut" >&2; exit 1; }
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$profile" \
  --proxy-server="127.0.0.1:9" --proxy-bypass-list="<-loopback>;127.0.0.1:$port;fonts.googleapis.com;fonts.gstatic.com" \
  --window-size="$win","$height" --virtual-time-budget=3000 --screenshot="$out" \
  "http://127.0.0.1:$port/$page" 2>/dev/null
ls -la "$out" 2>/dev/null; kill $server 2>/dev/null; wait $server 2>/dev/null || true
