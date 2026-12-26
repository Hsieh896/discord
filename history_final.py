import re
from playwright.sync_api import Playwright, sync_playwright, expect
import random
import os
import requests
WEBHOOK = "https://discord.com/api/webhooks/1585647781660328046/yM9fWiT2NKs5lJbLjHZuACfbX9WUk8XQIq5z2Ibrr92X_N_qLcoPhgTly6A7_aUDLSeM"
def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.go-calendar.com/history/events/12-26")
    locators = page.locator(".text-left")
    texts = locators.all_inner_texts()
    print(texts)
    newslist = []
    for x in range(3):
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
    print(string)
    requests.post(WEBHOOK, json={"embeds": [embed]})
    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
