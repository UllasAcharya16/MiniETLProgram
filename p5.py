dict1 = {"Python": 80, "SQL": 90}
dict2 = {"GCP": 85, "Python": 95}

dict1.update(dict2)

print(dict1)

merged = {}

for key, value in dict1.items():
    merged[key] = value

for key, value in dict2.items():
    merged[key] = value

print(merged)