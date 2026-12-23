from datetime import date, datetime, timedelta

now = datetime.now().date()
d2 = date(2028, 5, 20)
diff = d2 - now
print(diff.days)  # 356