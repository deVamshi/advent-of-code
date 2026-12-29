freq = {}
with open("day1_input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = int(line.strip())
        freq[line] = freq.get(line, 0) + 1


sortedTuples = sorted(freq.items(), key=lambda item: item[1], reverse=True)

if len(sortedTuples) > 3:
    sortedTuples = sortedTuples[:3]

# need 3 most occured values
out = 1
for key, _ in sortedTuples:
    out *= key

print(out)
