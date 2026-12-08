numbers = [1, 2, 2, 3, 3, 3, 4, 4]

count = {}

for num in numbers:
    if num in count:
        count[num] += 1
    else:
        count[num] = 1

print(count)

most_frequent = max(count, key=count.get)

print(most_frequent)
