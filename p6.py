list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

list3 =[]

for num in list1:
    if num in list2:
        list3.append(num)

print(list3)