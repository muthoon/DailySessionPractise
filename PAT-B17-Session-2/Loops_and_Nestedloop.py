# for loop & while loop are two loops which are there in python
print("Numbers which are before 10")
for i in range(10):
    print(i)

print("Numbers which start from 1 and ends before 10")
for i in range (1,10):
    print(i)

print("Numbers which start from 1 & ends before 10 but in-between difference is 2")
for i in range (1,10,2):
    print(i)



# Reverse order
print("Number should be printed in Reverse Order")
for i in range(10,0,-1):
    print(i)

print("Number should be printed in Reverse order with -2 as condition")
for i in range(10,0,-2):
    print(i)

print("Display string value using for loop")
str1 = 'Hello'
for i in str1:
    print(i)

print("Display string numbers in loop")
str2 = '123456789'
for i in str2:
    print(i)

print("Display values of list using for loop")
list1 = ['hello', 'world', 1, 2, 3]
for i in list1:
    print(i)

# while checks for a condition to be true to execute the while block

print("While loop by validation the condition")
a = 0
while a < 5:
    print(a)
    a += 1

# Nested loop -> Loop inside loop -> more than one looping is called nested loop
print("Nested loop using for and while loop")
for i in range(1,10):
    while i < 5:
        print(i)
        i += 1

