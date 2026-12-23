from datetime import date, datetime, timedelta
import requests
import os
WEBHOOK = os.environ["DISCORD_WEBHOOK_FOR_EXAM"]
now = datetime.now().date()
d2 = date(2028, 5, 20)
diff = d2 - now
msg = f"# 你只剩{diff.days}天就要會考了！！！"  # 356
requests.post(WEBHOOK, json={"content": msg})
