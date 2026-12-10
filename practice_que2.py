# 1st question
def check_even_odd(num):
    if num % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")

num = int(input("Enter a number: "))

check_even_odd(num)

# 2nd question
def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact

num = int(input("Enter a number: "))

result = factorial(num)

print("Factorial is:", result)

#3rd question
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()