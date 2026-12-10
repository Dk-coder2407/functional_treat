#1st

x = 10
y = x
x = 25
print(y)

#2nd
 
def calculate_total(price, tax=5):
    return price + tax

print(calculate_total(20))

#3rd

for i in range(2, 9, 3):
    print(i, end=" ")

#4th

for num in [1, 2, 3, 4, 5]:
    if num == 3:
        break
    print(num, end=" ")

#5th

for i in range(3):
    for j in range(2):
        print("Python")

#6th

text = " diwali festival "
result = text.strip().upper().replace("FESTIVAL", "LIGHTS")
print(result)

#7no que

nums = [10, 20, 30]
nums.append(40)
nums.pop(1)
print(nums)

#8th

colors = ("red", "green", "blue")
colors[1] = "yellow"
print(colors)

#9th

student = {"name": "Aarav", "grade": "A"}
print(student.get("age", 15))

#10th

a = {1, 2, 3, 3}
b = {3, 4}
print(len(a.union(b)))



