from pathlib import Path
from collections import Counter
from math import prod

data = Path("input/day01.txt").read_text().splitlines()
numbers = [int(num) for num in data]
item_counts = Counter(numbers)

top_3_Items = item_counts.most_common(3)
total = prod(int(item[0]) for item in top_3_Items)
print(f"Total part 1: {total}")

lowest_3_Items = item_counts.most_common()[-3:]
lowest_total = prod(int(item[0]) for item in lowest_3_Items)
print(f"Total part 2: {lowest_total}")