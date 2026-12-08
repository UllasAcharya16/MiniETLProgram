numbers = [10, 50, 30, 80, 60, 80]

high = float('-inf')
second = float('-inf')

for num in numbers:
    if num > high:
        second = high
        high = num

    if high > num > second:
        second = num

print(second)