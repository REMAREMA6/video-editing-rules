"""Attach to the persistent browser over CDP, do one thing, detach.
usage:
  cdp.py goto URL [shot.jpg] [wait_s]   open URL in the shared tab, screenshot, list video links
  cdp.py click "text or css" [shot.jpg] click an element, screenshot
  cdp.py links                          list video links on the current page
  cdp.py media                          list media URLs the page has requested
"""
import sys, json, re, asyncio
from playwright.async_api import async_playwright

PAT = re.compile(r"(bilibili\.com/video/|youtube\.com/watch|youtube\.com/shorts/|tiktok\.com/@[^/]+/video/|instagram\.com/(reel|p)/|dailymotion\.com/video/)")

async def main():
    cmd = sys.argv[1]
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        if cmd == "goto":
            await page.goto(sys.argv[2], wait_until="domcontentloaded", timeout=60000)
            await page.wait_for_timeout(int(float(sys.argv[4] if len(sys.argv) > 4 else 4) * 1000))
        elif cmd == "click":
            t = sys.argv[2]
            loc = page.locator(t) if t[:1] in ".#[" or "=" in t else page.get_by_text(t, exact=False)
            await loc.first.click(timeout=15000); await page.wait_for_timeout(3000)
        print("TITLE:", await page.title()); print("URL:", page.url)
        if cmd in ("goto", "click", "links"):
            items = await page.eval_on_selector_all("a[href]", "els => els.map(e => [e.href, (e.innerText||e.title||'').trim().slice(0,80)])")
            seen = set()
            for href, txt in items:
                h = href.split("?")[0] if "bilibili" in href else href
                if PAT.search(h) and h not in seen:
                    seen.add(h); print("LINK:", h, "|", txt.replace("\n", " "))
            body = (await page.inner_text("body"))[:600].replace("\n", " ")
            print("TEXT:", body)
        if len(sys.argv) > 3 and sys.argv[3].endswith(".jpg") or (cmd == "click" and len(sys.argv) > 3):
            out = sys.argv[3]
            await page.screenshot(path="/tmp/full.png")
            import cv2
            im = cv2.imread("/tmp/full.png"); im = cv2.resize(im, (720, int(im.shape[0] * 720 / im.shape[1])))
            cv2.imwrite(out, im, [cv2.IMWRITE_JPEG_QUALITY, 45])
        await b.close() if False else None   # detach only; the browser keeps running

asyncio.run(main())
