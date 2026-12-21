#!/bin/bash
# Shows the Codespace's Chromium on a web page (noVNC) so Victor can sign in from his phone.
# The saved profile keeps the session; CDP stays on 9222 for automation.
set -e
L=/workspaces/video-editing-rules/lab/browser
PROFILE=/workspaces/video-editing-rules/lab/browser-profile
which x11vnc >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq x11vnc > /dev/null)
[ -d $L/noVNC ] || git clone -q --depth 1 https://github.com/novnc/noVNC.git $L/noVNC
python3 -c "import websockify" 2>/dev/null || pip install -q websockify
# stop the headless browser I started earlier
pkill -f "remote-debugging-port=9222" || true; sleep 2
pkill -f "Xvfb :99" || true; pkill x11vnc || true; pkill -f websockify || true; sleep 1
setsid nohup Xvfb :99 -screen 0 480x900x24 > /tmp/xvfb.log 2>&1 < /dev/null &
sleep 2
CHROME=$(python3 -c "from playwright.sync_api import sync_playwright as s;p=s().start();print(p.chromium.executable_path);p.stop()")
DISPLAY=:99 setsid nohup "$CHROME" --remote-debugging-port=9222 --user-data-dir=$PROFILE --no-first-run \
  --no-default-browser-check --window-position=0,0 --window-size=480,900 --lang=en-US \
  https://accounts.google.com/ServiceLogin?continue=https://www.youtube.com/ > /tmp/chrome.log 2>&1 < /dev/null &
setsid nohup x11vnc -display :99 -forever -shared -nopw -localhost -rfbport 5900 -quiet > /tmp/x11vnc.log 2>&1 < /dev/null &
sleep 2
setsid nohup python3 -m websockify --web $L/noVNC 6080 localhost:5900 > /tmp/ws.log 2>&1 < /dev/null &
sleep 3
curl -s -o /dev/null -w "novnc %{http_code}\n" http://localhost:6080/vnc.html
curl -s http://127.0.0.1:9222/json/version | head -2
