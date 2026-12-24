import os
import random
from datetime import datetime, timedelta

random.seed(42)

os.makedirs("data/raw", exist_ok=True)

start = datetime(2026, 10, 12, 8, 0, 0)
rows = ["event_id,user_id,event_time,event_type,device_id"]

for i in range(10000):
    uid = f"u{random.randint(1, 2000)}"
    t = start + timedelta(minutes=random.randint(0, 7 * 24 * 60))
    event_type = random.choice(["login", "click", "view", "logout"])
    device = random.choice(["android", "ios", "web"])

    # 制造少量异常
    if i % 500 == 0:
        uid = ""
    if i % 700 == 0:
        t_str = "not-a-time"
    else:
        t_str = t.strftime("%Y-%m-%dT%H:%M:%S")

    rows.append(f"e{i},{uid},{t_str},{event_type},{device}")

# 制造重复 event_id
rows.append(rows[10])

with open("data/raw/sample_events.csv", "w", encoding="utf-8") as f:
    f.write("\n".join(rows))

print("generated data/raw/sample_events.csv")