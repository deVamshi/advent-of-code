import heapq
from functools import reduce

freq = {}
with open("day1_input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = int(line.strip())
        freq[line] = freq.get(line, 0) + 1

three_least_common = heapq.nsmallest(3, freq.items(), key=lambda item: item[1])


result = reduce(lambda acc, t: t[0] * acc, three_least_common, 1)

print(result)
