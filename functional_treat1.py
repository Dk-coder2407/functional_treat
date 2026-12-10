
# Data Analyzer and Transformer Program

# Global variable
dataset_summary = {}
data = []


def input_data():
    """Function to input 1D or 2D array data."""
    global data

    values = input("\nEnter data for a 1D array (separated by spaces): ")

    if ";" in values:
        data = [
            [int(x.strip()) for x in row.replace(",", " ").split()]
            for row in values.split(";")
        ]
    else:
        data = [
            int(x.strip())
            for x in values.replace(",", " ").split()
        ]

    print("\nData has been stored successfully!")


def get_flat_data():
    """Function to convert 2D list into 1D list."""
    if not data:
        return []

    if isinstance(data[0], list):
        return [value for row in data for value in row]

    return data


def calculate_summary(*args, **kwargs):
    """Function to calculate and display dataset summary."""
    global dataset_summary

    if args:
        values = list(args)
    else:
        values = get_flat_data()

    if not values:
        print("No data available!")
        return

    dataset_summary = {
        "Total elements": len(values),
        "Minimum value": min(values),
        "Maximum value": max(values),
        "Sum of all values": sum(values),
        "Average value": sum(values) / len(values)
    }

    print("\nData Summary:")
    for key, value in dataset_summary.items():
        if key == "Average value":
            print(f"- {key}: {value:.2f}")
        else:
            print(f"- {key}: {value}")

    if kwargs:
        print("\nAdditional Information:")
        for key, value in kwargs.items():
            print(f"- {key}: {value}")


def factorial(n):
    """Function to calculate factorial using recursion."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def filter_data():
    """Function to filter data using lambda function."""
    if not data:
        print("\nPlease input data first!")
        return

    threshold = int(input("\nEnter a threshold value to filter out data above this value: "))

    values = get_flat_data()

    filtered_data = list(filter(lambda x: x >= threshold, values))

    print(f"\nFiltered Data (values >= {threshold}):")
    print(", ".join(map(str, filtered_data)))


def sort_data():
    """Function to sort data in ascending or descending order."""
    if not data:
        print("\nPlease input data first!")
        return

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")

    choice = int(input("\nEnter your choice: "))

    values = get_flat_data()

    if choice == 1:
        sorted_data = sorted(values)
        print("\nSorted Data in Ascending Order:")
        print(", ".join(map(str, sorted_data)))

    elif choice == 2:
        sorted_data = sorted(values, reverse=True)
        print("\nSorted Data in Descending Order:")
        print(", ".join(map(str, sorted_data)))

    else:
        print("\nInvalid sorting choice!")


def display_statistics():
    """Function to return multiple dataset statistics."""
    values = get_flat_data()

    if not values:
        print("\nPlease input data first!")
        return None

    minimum = min(values)
    maximum = max(values)
    total = sum(values)
    average = total / len(values)

    return minimum, maximum, total, average


def display_dataset_statistics():
    """Function to display multiple returned statistics."""
    result = display_statistics()

    if result is None:
        return

    minimum, maximum, total, average = result

    print("\nDataset Statistics:")
    print(f"- Minimum value: {minimum}")
    print(f"- Maximum value: {maximum}")
    print(f"- Sum of all values: {total}")
    print(f"- Average Value: {average:.2f}")


# Main Program

print("Welcome to the Data Analyzer and Transformer Program")

while True:

    print("\nMain Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    choice = input("Please enter your choice: ")

    if choice == "1":

        input_data()

    elif choice == "2":

        if not data:
            print("\nPlease input data first!")
        else:
            calculate_summary()

    elif choice == "3":

        number = int(input("\nEnter a number to calculate its factorial: "))

        if number < 0:
            print("\nFactorial is not defined for negative numbers.")
        else:
            print(f"\nFactorial of {number} is: {factorial(number)}")

    elif choice == "4":

        filter_data()

    elif choice == "5":

        sort_data()

    elif choice == "6":

        display_dataset_statistics()

    elif choice == "7":

        print("\nThank you for using the Data Analyzer and Transformer Program. Goodbye!")
        break

    else:

        print("\nInvalid choice! Please enter a number between 1 and 7.")
