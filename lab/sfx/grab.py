"""Open a soundboard page in the real browser, press play, and save the audio it loads."""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222", timeout=60000)
        ctx = b.contexts[0]
        pg = await ctx.new_page()
        got = []
        async def on_resp(r):
            ct = (r.headers.get("content-type") or "").lower()
            if ct.startswith("audio/") or any(r.url.split("?")[0].lower().endswith(e) for e in (".mp3", ".ogg", ".wav", ".m4a", ".webm")):
                try:
                    body = await r.body()
                    if len(body) > 2000: got.append((r.url, ct, body))
                except Exception as e:
                    print("body error", r.url[:80], e)
        pg.on("response", lambda r: asyncio.ensure_future(on_resp(r)))
        await pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
        await asyncio.sleep(6)
        print("title:", await pg.title())
        # also look for audio sources written in the page
        srcs = await pg.evaluate("() => [...document.querySelectorAll('audio, source, [data-src], [data-url]')].map(e => e.src || e.getAttribute('data-src') || e.getAttribute('data-url')).filter(Boolean)")
        print("sources in page:", srcs[:5])
        for sel in ["button[aria-label*='play' i]", "[class*='play' i]", "button:has-text('Play')", "audio"]:
            loc = pg.locator(sel).first
            if await loc.count():
                try:
                    await loc.click(timeout=5000); print("clicked", sel); break
                except Exception as e: print("click failed", sel, str(e)[:80])
        await asyncio.sleep(8)
        if not got and srcs:
            r = await pg.request.get(srcs[0]); body = await r.body()
            got.append((srcs[0], r.headers.get("content-type", ""), body))
        for i, (u, ct, body) in enumerate(got[:3]):
            ext = ".mp3" if "mpeg" in ct or u.split("?")[0].endswith(".mp3") else ".audio"
            f = OUT.with_name(OUT.stem + (f"_{i}" if i else "") + ext); f.write_bytes(body)
            print("saved", f, len(body), ct, u[:120])
        if not got: print("no audio captured")
        await pg.close()
asyncio.run(main())
