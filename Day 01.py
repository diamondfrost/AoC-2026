with open("day1input.txt", "r") as f:
    numbers = [int(line) for line in f if line.strip()]

# count frequencies in O(N)
counts = {}
for n in numbers:
    counts[n] = counts.get(n, 0) + 1

# Sort the numbers by frequency and then slice the top 3
top_3 = sorted(counts, key=counts.get, reverse=True)[:3]
answer = top_3[0] * top_3[1] * top_3[2]
print(answer)