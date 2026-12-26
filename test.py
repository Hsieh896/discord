
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # 記錄失敗的網路請求
    page.on(
        "requestfailed",
        lambda request: print(
            "REQUEST FAILED:",
            request.url,
            request.failure
        )
    )

    response = page.goto(
        "https://news.cts.com.tw/today_history",
        wait_until="domcontentloaded",
        timeout=30000
    )

    print("HTTP Status:", response.status if response else None)
    print("Final URL:", page.url)
    print("Title:", page.title())

    page.wait_for_timeout(5000)

    locator = page.locator(
        ".today-history-gallery-card-overlay"
    )

    print("Selector Count:", locator.count())

    print("Body Text:")
    print(page.locator("body").inner_text()[:3000])

    # 保存完整 HTML 和截圖
    with open("debug.html", "w", encoding="utf-8") as f:
        f.write(page.content())

    page.screenshot(
        path="debug.png",
        full_page=True
    )

    browser.close()
