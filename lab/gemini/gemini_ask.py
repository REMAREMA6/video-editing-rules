"""Ask Gemini web a question through the Codespace browser (CDP attach, then detach).

usage: python3 gemini_ask.py PROMPT_FILE OUT_PREFIX [--url YOUTUBE_URL] [--new]
Writes OUT_PREFIX.txt (Gemini's answer), OUT_PREFIX.page.txt (whole page text) and OUT_PREFIX.png.
The answer is inference by Gemini, not measurement.
"""
import asyncio, sys, time, pathlib
from playwright.async_api import async_playwright

prompt_file, out = sys.argv[1], sys.argv[2]
url = sys.argv[sys.argv.index("--url") + 1] if "--url" in sys.argv else ""
new_chat = "--new" in sys.argv
prompt = pathlib.Path(prompt_file).read_text()
if url:
    prompt = prompt.replace("{URL}", url)
# keep only the prompt body (after the --- line) if the file has a header
if "\n---\n" in prompt:
    prompt = prompt.split("\n---\n", 1)[1].strip()

ANSWER_JS = """() => {
  const sel = ['model-response', '.model-response-text', 'message-content', '[class*="response-content"]'];
  for (const s of sel) { const els = document.querySelectorAll(s); if (els.length) return els[els.length-1].innerText; }
  return '';
}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        pg = next((x for x in ctx.pages if "gemini.google.com" in x.url), None)
        if pg is None or new_chat:
            pg = pg or (ctx.pages[0] if ctx.pages else await ctx.new_page())
            await pg.goto("https://gemini.google.com/app", wait_until="domcontentloaded")
            await asyncio.sleep(5)
        await pg.bring_to_front()
        before = await pg.evaluate(ANSWER_JS)
        box = pg.locator('div.ql-editor[contenteditable="true"], rich-textarea div[contenteditable="true"]').first
        await box.wait_for(state="visible", timeout=30000)
        for _ in range(2):
            await pg.keyboard.press("Escape"); await asyncio.sleep(0.5)
        try:
            await box.click(timeout=5000)
        except Exception:
            await pg.keyboard.press("Escape"); await asyncio.sleep(1)
            await box.click(force=True)
        await pg.keyboard.insert_text(prompt)
        await asyncio.sleep(1.5)
        sent = False
        for s in ['button[aria-label*="Send"]', 'button.send-button']:
            btn = pg.locator(s)
            if await btn.count():
                await btn.last.click(); sent = True; break
        if not sent:
            await pg.keyboard.press("Enter")
        # wait for the answer to appear and stop changing
        t0, last, same = time.time(), "", 0
        while time.time() - t0 < 600:
            await asyncio.sleep(5)
            cur = await pg.evaluate(ANSWER_JS)
            busy = await pg.locator('button[aria-label*="Stop"]').count()
            if cur and cur != before and cur == last and not busy:
                same += 1
                if same >= 3: break
            else:
                same = 0
            last = cur
        pathlib.Path(out + ".txt").write_text(last or "")
        pathlib.Path(out + ".page.txt").write_text(await pg.evaluate("() => document.body.innerText"))
        await pg.screenshot(path=out + ".png", full_page=False)
        print("answer chars:", len(last or ""), "| waited s:", int(time.time() - t0))
        # detach only: the browser and the session stay running
asyncio.run(main())
