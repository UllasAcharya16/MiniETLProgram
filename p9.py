employees = [
    {"id": 1, "name": "Ullas", "salary": 25000},
    {"id": 2, "name": "Rahul", "salary": 40000},
    {"id": 3, "name": "Priya", "salary": 50000}
]

#extract names
names = [emp["name"] for emp in employees]
print("Names:", names)

#filter > 30000
filtered = [emp for emp in employees if emp["salary"] > 30000]
print("Filtered", filtered)

#Average Sal
total = sum([emp["salary"] for emp in employees])
Average = round(total/ len(employees) , 2)

print("Average:" , Average)

#new column
for emp in employees:
    emp["Anual_Salary"] = emp["salary"] * 12
print("Employees:" , employees)

#Eaning more than 3lpa

result = [emp for emp in employees if emp["Anual_Salary"] > 300000]

print("Employees above 3 LPA:", result)