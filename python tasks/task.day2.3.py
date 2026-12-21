#1

print(type(25))
print(type(25.0))
print(type("25"))

#2

num = 10 + 5

print(type(num))
print(num.real)
print(num.imag)


#3

a = False
b = "False"

print(type(a))
print(type(b))


#4

a = 10
print(type(a))

a = "Ten"
print(type(a))

#5

a = 75
b = 60

print(a == b)

#6

file1 = 8 
file2 = 5 

print(file1 != file2)

#7 

ravi = 20
anita = 22

print(ravi < anita)
print(anita > ravi)

#8

score = 40
pass_mark = 40

print(score >= pass_mark)

#9

weight = 15
limit = 15

print(weight <= limit)

#10

names = ["Raju", "Ram", "Krishna", "Arun", "John"]

print(names)


#11

print(names[2])

#12

print(names[-2])

#13

print(names[:3])
print(names[-2:])


#14


print(len(names))

a = names[0]
b = names[:1]

print(a)
print(b)

print(type(a))
print(type(b))


#15

word = "python"

print(word[0])
print(word[1])


#16

word = "python"

print( word [1:4])


#17

a = "raju"
b = "kumar"

print( a + b)

#18

a = " Raju kumar"

new_name = name.replace("kumer","kumar")

print(name)
print(new_name)

#19

text = "red red blue"

new_text = text.replace("red", "green")

print(new_text)

#20

names = ["Raju", "Ram"]

names.append("Arun")

print(names)

#21

names = ["Raju", "Ram", "Arun"]

names.insert(1, "Anita")

print(names)

#22

names = ["Raju", "Ram"]

names.extend(["Anita", "Arun"])

print(names)

#23

names = ["Ram", "Anita", "Ram", "Arun"]

print(names.index("Ram"))
print(names.count("Ram"))

#24

marks = [70, 85, 90, 75]

print(marks[1])
print(marks[:2])
print(len(marks))

#25

names = ["Raju", "Ram", "Anita"]

names[1] = "Ramesh"

print(names)
print(len(names))

#26

marks = [80, 65, 90, 75]

marks.sort()

print(marks)

#27

marks = [80, 65, 90]

marks.reverse()

print(marks)


#28

names = ["Ram", "Anita", "Ram", "Arun"]

names.remove("Ram")

print(names)


#29

names = ["Raju", "Ram", "Anita"]

removed = names.pop(1)

print(removed)
print(names)

#30

names = ["Raju", "Ram", "Anita"]

removed = names.pop()

print(removed)
print(names)

#31

names = ["Raju", "Ram", "Anita", "Arun"]

del names[:2]

print(names)


#32

names = ["Raju", "Ram", "Anita"]

names.clear()

print(names)
print(len(names))


#33

resolution = (1920, 1080)

print(type(resolution))
print(resolution[0])
print(resolution[-1])
print(len(resolution))

#34

scores = (80, 90, 80, 75)

print(scores[-2:])

#35

scores = (80, 90, 80, 75)

print(scores.count(80))
print(scores.index(80))

#36

score = (80,)

print(score)
print(type(score))


#37

scores = (70, 85, 90)

new_scores = (75,) + scores[1:]

print(scores)
print(new_scores)