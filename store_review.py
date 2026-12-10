print("=" * 55)
print("        WELCOME TO INVENTORY LIST ANALYZER!")
print("=" * 55)


inventory = []          
item_quantities = []    
item_dict = {}          
categories = set()      


print("\nEnter inventory items below.")
print("Quantity must be a non-negative whole number.\n")


while True:

 
    while True:
        name = input("Enter item name: ").strip().lower()

        if name == "":
            print("Item name cannot be empty. Please try again.")
        else:
            break

   
    while True:
        category = input("Enter category: ").strip().lower()

        if category == "":
            print("Category cannot be empty. Please try again.")
        else:
            break


    while True:
        quantity_input = input("Enter quantity: ").strip()

        try:
            quantity = int(quantity_input)

            if quantity < 0:
                print("Quantity cannot be negative.")
            else:
                break

        except ValueError:
            print("Invalid quantity. Please enter a whole number.")

 
    inventory.append((name, category, quantity))
    item_quantities.append(quantity)
    item_dict[name] = quantity
    categories.add(category)

    print("\nItem added successfully!")

    
    while True:
        choice = input(
            "\nDo you want to add more items? (y/n): "
        ).strip().lower()

        if choice == "y" or choice == "n":
            break
        else:
            print("Please enter only y or n.")

    if choice == "n":
        break



total_items = len(inventory)
total_quantity = sum(item_quantities)

average_quantity = total_quantity / total_items
maximum_quantity = max(item_quantities)
minimum_quantity = min(item_quantities)



most_stocked = max(inventory, key=lambda item: item[2])
least_stocked = min(inventory, key=lambda item: item[2])


sorted_categories = sorted(categories)



sorted_by_quantity = sorted(
    inventory,
    key=lambda item: item[2],
    reverse=True
)


print("\n\n" + "=" * 15 + " INVENTORY SUMMARY " + "=" * 15)

# Total Different Items
print(f"\nTotal Different Items: {total_items}")

item_names = ", ".join(
    item[0].title() for item in inventory
)

print(
    f"Explanation: You entered {total_items} different items: "
    f"{item_names}."
)


# Total Quantity
quantity_expression = " + ".join(
    str(quantity) for quantity in item_quantities
)

print(f"\nTotal Quantity in Stock: {total_quantity}")

print(
    f"Explanation: Sum of all quantities: "
    f"{quantity_expression} = {total_quantity}"
)


# Average
print(
    f"\nAverage Quantity per Item: "
    f"{average_quantity:.2f}"
)

print(
    f"Explanation: Average = {total_quantity} total / "
    f"{total_items} items"
)


# Most Stocked
print(
    f"\nMost Stocked Item: "
    f"{most_stocked[0].title()} "
    f"({most_stocked[2]} units)"
)

print(
    f"Explanation: {most_stocked[0].title()} "
    f"has the highest quantity among all items."
)


# Least Stocked
print(
    f"\nLeast Stocked Item: "
    f"{least_stocked[0].title()} "
    f"({least_stocked[2]} units)"
)

print(
    f"Explanation: {least_stocked[0].title()} "
    f"has the lowest quantity."
)

print("\n" + "-" * 45)

print(
    f"\nUnique Categories in Inventory: {categories}"
)

print(
    "Explanation: Categories are taken from user input "
    "and converted to lowercase."
)

print("No duplicates are shown here.")


print("\n" + "-" * 45)

print("\n📦 Items Sorted by Quantity (High to Low):\n")

for index, (name, category, quantity) in enumerate(
    sorted_by_quantity,
    start=1
):
    print(
        f"{index}. {name.title()} - {quantity} units"
    )

print(
    "\nExplanation: Items are sorted using the quantity "
    "field from highest to lowest."
)


print("\n" + "-" * 45)

print("\n📁 Categories in Alphabetical Order:\n")

for index, category in enumerate(
    sorted_categories,
    start=1
):
    print(f"{index}. {category}")

print(
    "\nExplanation: The set of unique categories was "
    "sorted alphabetically for display."
)


print("\n" + "=" * 15 + " END OF REPORT " + "=" * 15)