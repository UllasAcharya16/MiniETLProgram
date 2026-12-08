

employees = [
    {"name": "Rahul", "salary": 30000},
    {"name": "Amit", "salary": 45000},
    {"name": "Priya", "salary": 25000}
]

result = sorted(employees, key=lambda emp: emp["salary"], reverse=True)

print(result)



students = {
    "Ullas": 85,
    "Rahul": 92,
    "Priya": 78,
    "Amit": 95,
    "Sneha": 88
}

#by Keys
result = dict(sorted(students.items()))

print(result)

result = dict(sorted(students.items() , key = lambda x:x[0]))

print(result)

#by values
result = dict(sorted(students.items() , key = lambda x:x[1]))

print(result)

#for Descending add reverse = True atlast


employees = {
    101: {"name": "Ullas", "salary": 30000},
    102: {"name": "Rahul", "salary": 50000},
    103: {"name": "Priya", "salary": 40000},
    104: {"name": "Amit", "salary": 60000}
}

#Salary

result = dict(
    sorted(
        employees.items(),
        key=lambda x: x[1]["salary"]
    )
)

print(result)

#Name

result = dict(
    sorted(
        employees.items(),
        key=lambda x: x[1]["salary"]
    )
)

print(result)

# Here:
#  -salary sorts salary in descending order.
#  name sorts alphabetically in ascending order.

employees = [
    {"name": "Rahul", "salary": 40000},
    {"name": "Amit", "salary": 50000},
    {"name": "Priya", "salary": 40000},
    {"name": "Ullas", "salary": 50000}
]

result = sorted(
    employees,
    key=lambda x: (-x["salary"], x["name"])
)

print(result)