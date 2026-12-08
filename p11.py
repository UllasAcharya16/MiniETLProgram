def validate_emp(employees):
    valid = []
    invalid = []
    for emp in employees:
        if (
            "id" in emp
            and emp.get("name")
            and emp.get("salary" ,0) > 0
        ):
            valid.append(emp)
        else:
            invalid.append(emp)
        
    return valid , invalid
    

employees = [
    {"id": 1, "name": "Ullas", "salary": 25000},
    {"id": 2, "name": "Rahul", "salary": 40000},
    {"id": 3, "name": "", "salary": 30000},
    {"name": "Priya", "salary": 50000},
    {"id": 5, "name": "Kiran", "salary": -1000},
    {"id": 6, "name": "Amit", "salary": 0}
]

valid , invalid = validate_emp(employees)

print("Valid Records:")
for emp in valid:
    print(emp)

print("\nInvalid Records:")
for emp in invalid:
    print(emp)
    
    
records = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"},
    {"id": 1, "name": "Alex"},
    {"id": 3, "name": "C"}
]