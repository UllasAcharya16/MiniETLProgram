numbers = [10, 20, 30, 20, 40, 10, 50]

dub = []
s = set()

for num in numbers:
    if num in s:
        dub.append(num)
    else:
        s.add(num)

print(dub)