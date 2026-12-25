import re
from playwright.sync_api import Playwright, sync_playwright, expect
import random
import os
import requests
WEBHOOK = os.environ["DISCORD_WEBHOOK_FOR_HISTORY"]
def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.on("requestfailed", lambda r: print("failed:", r.url))
    page.goto(
        "https://news.cts.com.tw/today_history",
        wait_until="domcontentloaded"
        )

    locators = page.locator(".today-history-gallery-card-overlay")
    locators.first.wait_for(state="attached")
    texts = locators.all_inner_texts()
    print(texts)
    newslist = []
    for x in range(min(3, len(texts))):
        ran = random.randrange(len(texts))
        wantappend = texts[ran]
        newslist.append(wantappend)
        texts.remove(wantappend)
    string = "## =====今日歷史====="
    for eachnews in newslist:
        eachnews = eachnews.replace("\n\n", "\n")
        string = f"{string}\n{eachnews}"
    embed = {
        "description": string,
        "color": 0x5865F2
        }

    requests.post(WEBHOOK, json={"embeds": [embed]})

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
