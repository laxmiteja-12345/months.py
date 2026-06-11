import datetime

for i in range(1, 13):
    month = datetime.date(2026, i, 1).strftime("%B")
    print(month)