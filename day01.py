from pathlib import Path
from collections import Counter

data = Path("input/day01.txt").read_text().splitlines()
itemCounts = Counter(data)

top3Items = itemCounts.most_common(3)
total = int(top3Items[0][0]) * int(top3Items[1][0]) * int(top3Items[2][0])
print(total)

lowest3Items = itemCounts.most_common()[:-4:-1]
lowestTotal = int(lowest3Items[0][0]) * int(lowest3Items[1][0]) * int(lowest3Items[2][0])
print(lowestTotal)