timeout 5 curl -s http://127.0.0.1:9222/json/version | head -2 || echo "CDP http no answer"
pgrep -af chrome | grep -c remote-debugging
python3 - <<'P'
import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222", timeout=20000)
        print("connected, pages:", [pg.url[:60] for pg in b.contexts[0].pages])
asyncio.run(m())
P
