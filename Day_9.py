import copy

def create_inventory():
    return [
        {
            "item": "Wireless Headphones",
            "details": {
                "price": 3500,
                "stock": 18,
                "rating": 4.6
            }
        },
        {
            "item": "Office Chair",
            "details": {
                "price": 7200,
                "stock": 8,
                "rating": 4.2
            }
        },
        {
            "item": "Electric Kettle",
            "details": {
                "price": 1800,
                "stock": 30,
                "rating": 3.9
            }
        },
        {
            "item": "Smart Watch",
            "details": {
                "price": 9500,
                "stock": 12,
                "rating": 4.8
            }
        }
    ]


def display(title, data):
    print("\n" + "-"*50)
    print(title)
    print("-"*50)
    for i, item in enumerate(data):
        d = item["details"]
        print(f"{i}. {item['item']}")
        print(f"   Price  : {d['price']}")
        print(f"   Stock  : {d['stock']}")
        print(f"   Rating : {d['rating']}")
    print("-"*50)


def apply_mutation(data, index):
    for i in range(len(data)):
        d = data[i]["details"]

        if d["rating"] >= 4.5:
            d["price"] *= 1.05
            if i == index:
                d["stock"] -= 3
        else:
            d["price"] *= 0.90
            if i == index:
                d["stock"] += 5

        if i == index:
            d["rating"] = round(d["rating"] + 0.1, 1)

    return data


def compare_data(original, modified):
    changed = 0
    unchanged = 0
    for i in range(len(original)):
        if original[i] != modified[i]:
            changed += 1
        else:
            unchanged += 1
    return (changed, unchanged)


# 🔹 MAIN PROGRAM

original_inventory = create_inventory()

roll_number = 24110011658
index = (roll_number % 7) % len(original_inventory)

print("\nSelected Index:", index)

# 1️⃣ ORIGINAL
display("ORIGINAL INVENTORY", original_inventory)

# 2️⃣ SHALLOW COPY
shallow_copy = copy.copy(original_inventory)
apply_mutation(shallow_copy, index)

display("SHALLOW COPY RESULT", shallow_copy)
display("ORIGINAL AFTER SHALLOW COPY (CHANGED)", original_inventory)

# 🔴 PROOF
print("\n[PROOF - SHALLOW COPY]")
print("Shallow copy affected original because both share nested dictionaries.")

# 3️⃣ DEEP COPY
fresh_inventory = create_inventory()

deep_copy = copy.deepcopy(fresh_inventory)
apply_mutation(deep_copy, index)

display("DEEP COPY RESULT", deep_copy)
display("ORIGINAL AFTER DEEP COPY (UNCHANGED)", fresh_inventory)

# 🟢 PROOF
print("\n[PROOF - DEEP COPY]")
print("Deep copy remained independent because it created separate nested objects.")

# 4️⃣ EXAMPLE DEMONSTRATION
print("\n[EXAMPLE DEMONSTRATION]")
print("Example: Modifying Electric Kettle in shallow copy also changed original.")
print("But in deep copy, modifying Electric Kettle did NOT change original.")

# 5️⃣ TUPLE SUMMARY
print("\nTUPLE SUMMARY")
print("Shallow Copy →", compare_data(original_inventory, shallow_copy))
print("Deep Copy →", compare_data(fresh_inventory, deep_copy))