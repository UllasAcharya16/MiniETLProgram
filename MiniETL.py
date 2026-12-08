#MINI ETL PROJECT
import json

# sales = [
#     {"order_id": 101, "customer": "Ullas", "quantity": 2, "price": 500},
#     {"order_id": 102, "customer": "Rahul", "quantity": 3, "price": 300},
#     {"order_id": 103, "customer": "Priya", "quantity": 1, "price": 1000},
#     {"order_id": 101, "customer": "Ullas", "quantity": 2, "price": 500},
#     {"order_id": 104, "customer": "Rahul", "quantity": 2, "price": None},
#     {"order_id": 105, "customer": "", "quantity": 1, "price": 400},
#     {"order_id": 106, "customer": "Ullas", "quantity": 4, "price": 200}
# ]
def extract_data():
    with open("PRACTICE/Revision/sales.txt", "r") as file:
        sales = json.load(file)

    return sales


def transform_data(sales):

    cleaned = []
    seen = set()

    # Step 1: Remove duplicates and clean records
    for record in sales:

        order_id = record.get("order_id")

        if order_id is None or order_id in seen:
            continue

        seen.add(order_id)

        customer = record.get("customer")
        quantity = record.get("quantity")
        price = record.get("price")

        # Handle missing values
        if not isinstance(customer, str) or not customer.strip():
            customer = "Unknown"

        if quantity is None:
            quantity = 0

        if price is None:
            price = 0

        # Calculate revenue
        revenue = quantity * price

        cleaned.append({
            "order_id": order_id,
            "customer": customer,
            "quantity": quantity,
            "price": price,
            "revenue": revenue
        })

    return cleaned


def calculate_total_revenue(records):

    total = 0

    for record in records:
        total += record["revenue"]

    return total


def group_by_customer(records):

    customer_revenue = {}

    for record in records:

        customer = record["customer"]
        revenue = record["revenue"]

        if customer in customer_revenue:
            customer_revenue[customer] += revenue
        else:
            customer_revenue[customer] = revenue

    return customer_revenue


def load_data(records):
    return records


# ETL execution

raw_data = extract_data()

cleaned_data = transform_data(raw_data)

total_revenue = calculate_total_revenue(cleaned_data)

customer_summary = group_by_customer(cleaned_data)

final_data = load_data(cleaned_data)


print("Cleaned Records:")
print(final_data)

print("\nTotal Revenue:")
print(total_revenue)

print("customer_summary :")
print(customer_summary )

print("\nRevenue By Customer:")
print(customer_summary)