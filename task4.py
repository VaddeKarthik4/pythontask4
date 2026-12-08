#1
print(type(-12))
print(type(0))
print(type(12.0))
print(type("-12"))

#2
time = 4.75
time_text = "4.75 seconds"
print(type(time))
print(type(time_text))

#3
num = 4 - 3j
print(num.real)
print(num.imag)

#4
value = False
print(type(value))
value = "False"
print(type(value))

#5
stock = 8
customer = 10
print(stock >= customer)

#6
box1 = 5
box2 = 5
print(box1 == box2)
print(box1 != box2)

#7
file_size = 12
limit = 12
print(file_size <= limit)

#8
task1 = 6
task2 = 9
print(task1 < task2)
print(task2 > task1)

#9
months = ["May", "January", "March", "July"]
print(months)
print(months[2])

#10
numbers = [45, 60, 75, 90, 100]
print(numbers[-2])

#11
numbers = [12, 24, 36, 48, 60]
print(numbers[1:4])

#12
cities = ["Hyderabad", "Chennai", "Bangalore", "Mumbai", "Delhi"]

print(len(cities))
print(cities[1:])

#13
filename = "report.pdf"

print(filename[:filename.index(".")])
print(filename[-3:])

#14
a = "weekly"
b = "report"

result = a + "-" + b

print(result)

#15
text = "The room is blue"

new_text = text.replace("blue", "green")

print(text)
print(new_text)

#16
text = "cat dog cat"

result = text.replace("cat", "bird")

print(result)

#17
word = "internship"

print(word[-2])
print(len(word))

#18
files = ["notes.txt", "report.pdf"]

files.append("photo.png")

print(files)

#19
queue = ["Neha", "Kiran", "Asha"]

queue.insert(1, "Dev")

print(queue)

#20
list1 = ["Monday", "Tuesday"]
list2 = ["Wednesday", "Thursday"]

list1.extend(list2)

print(list1)

#21
drinks = ["tea", "coffee", "tea", "juice"]

print(drinks.index("tea"))
print(drinks.count("tea"))

#22
marks = [72, 58, 86]

marks[1] = 68

print(marks)

#23
numbers = [42, 17, 35, 60]

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

#24
shopping = ["milk", "bread", "milk", "eggs"]

shopping.remove("milk")

print(shopping)

#25
cities = ["Delhi", "Pune", "Kochi"]

removed = cities.pop(0)

print(removed)
print(cities)

#26
colors = ["red", "blue", "green", "yellow"]

del colors[1:3]

print(colors)

#27
files = ["a.txt", "b.pdf", "c.png"]

files.clear()

print(files)
print(len(files))

#28
dimensions = (1280, 720)

print(type(dimensions))
print(dimensions[-1])
print(len(dimensions))

#29
numbers = (12, 15, 12, 18)

print(numbers[1:3])
print(numbers.index(12))
print(numbers.count(12))

#30
days = ("Monday",)

print(days)
print(type(days))

#31
coordinates = (5, 8, 12)

new_coordinates = (coordinates[0], 10, coordinates[2])

print(coordinates)
print(new_coordinates)

