records = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"},
    {"id": 1, "name": "A"},
    {"id": 3, "name": "C"}
]

unique_records = []
seen = set()

for record in records:
    if record["id"] not in seen:
        unique_records.append(record)
        seen.add(record["id"])

print(unique_records)