# Pattern Generator and Number Analyzer

print("=" * 65)
print("Welcome to the Pattern Generator and Number Analyzer!")
print("=" * 65)

while True:

    print("\nSelect an option:")
    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a Range of Numbers")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        while True:
            try:
                rows = int(input("Enter the number of rows for the pattern: "))

                if rows <= 0:
                    print("Invalid input! Number of rows must be positive.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter a valid number.")

        print("\nPattern:")

        for i in range(1, rows + 1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == "2":

        while True:
            try:
                rows = int(input("Enter the number of rows for the pattern: "))

                if rows <= 0:
                    print("Invalid input! Number of rows must be positive.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter a valid number.")

        print("\nPattern:")

        for i in range(1, rows + 1):

            # Print spaces
            for j in range(rows - i):
                print(" ", end="")

            # Print stars
            for j in range(2 * i - 1):
                print("*", end="")

            print()

    elif choice == "3":

        while True:
            try:
                rows = int(input("Enter the number of rows for the pattern: "))

                if rows <= 0:
                    print("Invalid input! Number of rows must be positive.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter a valid number.")

        print("\nPattern:")

        for i in range(rows, 0, -1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == "4":

        while True:
            try:
                start = int(input("\nEnter the start of the range: "))
                end = int(input("Enter the end of the range: "))

                if end <= start:
                    print("Invalid range! End number must be greater than start number.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter valid numbers.")

        total = 0

        print()

        for number in range(start, end + 1):

            # Check Odd or Even
            if number % 2 == 0:
                print(f"Number {number} is Even")
            else:
                print(f"Number {number} is Odd")

            # Add number to total
            total += number

        print(f"\nSum of all numbers from {start} to {end} is: {total}")

    elif choice == "5":

        print("\nThank you for using the Pattern Generator and Number Analyzer!")
        print("Goodbye!")
        break

    else:
        pass
        print("Invalid choice! Please select an option from 1 to 5.")

    print("\n" + "-" * 65)