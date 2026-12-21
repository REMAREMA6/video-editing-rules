"""Start a new Gemini web chat, upload a local file, then ask a question about it.

usage: python3 gemini_upload_ask.py FILE PROMPT_FILE OUT_PREFIX
Follow-up questions in the same chat: gemini_ask.py PROMPT_FILE OUT_PREFIX (without --new).
"""
import asyncio, sys, time, pathlib, re
from playwright.async_api import async_playwright

FILE, prompt_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
prompt = pathlib.Path(prompt_file).read_text()
if "\n---\n" in prompt: prompt = prompt.split("\n---\n", 1)[1].strip()
ANSWER_JS = """() => { const els = document.querySelectorAll('model-response, message-content');
  return els.length ? els[els.length-1].innerText : ''; }"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        pg = next((x for x in ctx.pages if "gemini.google.com" in x.url), None) or ctx.pages[0]
        await pg.goto("https://gemini.google.com/app", wait_until="domcontentloaded")
        await asyncio.sleep(6)
        await pg.bring_to_front()
        for _ in range(2):
            await pg.keyboard.press("Escape"); await asyncio.sleep(0.4)
        # open the + menu, then pick the upload item, catching the file chooser
        plus = pg.locator('button[aria-label*="upload" i], button[aria-label*="Add files" i], button[aria-label*="tools" i]').first
        await plus.click(timeout=10000)
        await asyncio.sleep(1.5)
        await pg.screenshot(path=out + ".menu.png")
        items = pg.get_by_text(re.compile(r"upload files|upload file|^files$", re.I)).locator("visible=true")  # only the item shown in the open menu
        n = await items.count()
        print("upload items:", n)
        async with pg.expect_file_chooser(timeout=15000) as fc:
            await items.first.click()
        chooser = await fc.value
        await chooser.set_files(FILE)
        print("file set")
        # wait for the upload to finish (the send button becomes usable / preview appears)
        await asyncio.sleep(25)
        box = pg.locator('div.ql-editor[contenteditable="true"], rich-textarea div[contenteditable="true"]').first
        await box.click(timeout=10000)
        await pg.keyboard.insert_text(prompt)
        await asyncio.sleep(1)
        before = await pg.evaluate(ANSWER_JS)
        for _ in range(30):
            btn = pg.locator('button[aria-label*="Send"]')
            if await btn.count() and await btn.last.is_enabled():
                await btn.last.click(); break
            await asyncio.sleep(3)
        t0, last, same = time.time(), "", 0
        while time.time() - t0 < 600:
            await asyncio.sleep(5)
            cur = await pg.evaluate(ANSWER_JS)
            busy = await pg.locator('button[aria-label*="Stop"]').count()
            if cur and cur != before and cur == last and not busy:
                same += 1
                if same >= 3: break
            else: same = 0
            last = cur
        pathlib.Path(out + ".txt").write_text(last or "")
        await pg.screenshot(path=out + ".png")
        print("answer chars:", len(last or ""), "| waited s:", int(time.time() - t0))
asyncio.run(main())
