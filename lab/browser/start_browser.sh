#!/bin/bash
# persistent Chromium with a saved profile and a CDP port (attach/detach at will)
PROFILE=/workspaces/video-editing-rules/lab/browser-profile; mkdir -p $PROFILE
CHROME=$(python3 -c "from playwright.sync_api import sync_playwright as s;p=s().start();print(p.chromium.executable_path);p.stop()")
pgrep -f "remote-debugging-port=9222" >/dev/null && { echo already running; exit 0; }
setsid nohup "$CHROME" --headless=new --remote-debugging-port=9222 --user-data-dir=$PROFILE \
  --no-first-run --no-default-browser-check --window-size=1280,900 --lang=en-US \
  about:blank > /tmp/chrome.log 2>&1 < /dev/null &
sleep 3; curl -s http://127.0.0.1:9222/json/version | head -3
