from collections import Counter
from zlib import crc32

maps = [["Leeds", "Leeds", "York", "Leeds"], ["York", "Leeds", "York", "York"]]
blocks = []
for rows in maps:
    for city, partial in Counter(rows).items():
        blocks.append((crc32(city.encode()) % 2, city, partial))
for target in (0, 1):
    total = Counter()
    for goal, city, partial in blocks:
        if goal == target:
            total[city] += partial
    print(f"reduce {target}: {dict(total)}")
print(f"{sum(map(len, maps))} rows became {len(blocks)} records in the exchange")
