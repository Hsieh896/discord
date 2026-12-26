import requests

url = "https://news.cts.com.tw/today_history"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
}

for name, h in [
    ("Default", {}),
    ("Browser UA", headers)
]:
    try:
        r = requests.get(
            url,
            headers=h,
            timeout=20
        )

        print(f"\n===== {name} =====")
        print("Status:", r.status_code)
        print("Server:", r.headers.get("Server"))
        print("Length:", len(r.text))
        print("Content:", r.text[:300])

    except Exception as e:
        print(name, "ERROR:", e)
