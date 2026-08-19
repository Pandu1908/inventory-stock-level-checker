inventory = {
    "Laptop": 10,
    "Mouse": 25,
    "Keyboard": 8,
    "Monitor": 5
}

print("----- INVENTORY -----")

for item, quantity in inventory.items():

    print(item, ":", quantity)

    if quantity <= 5:
        print("   ⚠️ Low Stock")
