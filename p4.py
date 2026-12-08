numbers = [1, 2, 3, 4, 5, 6, 7, 8]

freq = {"even" :[],
        "odd":[]}

for num in numbers:
    if num % 2 == 0:
        freq["even"].append(num)
    else:
        freq["odd"].append(num)
        
print(freq)