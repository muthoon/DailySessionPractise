username= "Muthoon"
print(type(username))  # type function is used to find the data type

# username = 123
# print(type(username))
#
# username = True
# print(type(username))
#
# username = 1.0
# print(type(username))

print(f"Hi! {username} welcome to python programming")



# Operators
# arithmatic operators
# boolean operators
# conditional operators
# logical operators

# arithmatic operators

a = 10
b = 20
print(a + b)
print(a - b)
print(a * b)
print(a / b) # division -> result will be in float
print(a // b) # floor division
print(a % b) # because a cannot be divided by b even once, so the remainder is simply a


# Boolean Operators
c = True
d = False
print(c)
print(d)

print("Conditional operator")
# Conditional Operators  -> <,>,!=,==, if, else, while

print(a>b)
print(a<b)
print(a!=b)
print(a==b)

e = 40
print(e)
print(id(e)) # is used for checking address where value of variable is stored
e = 'hello'
print(e)
print(id(e))
e = "'Hello'"
print(e)
print(id(e))

print(id(a))
print(id(b))
print(id(c))
e = 50
print(id(e))
f = 50
print(id(f))
a = 50
print(id(a))


# conditional statements -> if, else, elif, while

if a == e:
    print(True)
else:
    print(False)

# if-elif-else operation

a = 200
b = 300
c = 400

if a > b:
    print("a is greater")
elif b > c:
    print("b is greater")
else:
    print("c is greater")


# logical operator -> and, or, not

h = True
i = False
print(h and i)
print(h or i)
print(h is not i)

h = 'boy'
i = 'boy'
print(h is not i)
print(h and i)


j = 0
while j < 5:
    print('Hello World')
    j += 1 # same as writing j = j+1


"""
Hi
This
Is 
Multiline comments
"""

Year = 2025
print(type(Year))
print(Year)

height = 5.67
print(type(height))
print(height)

empty_var = ""
print(type(empty_var))
print(empty_var)

my_var = "Hello"
print(type(my_var))
print(my_var)

name = "Hello World"
print(len(name))
print(type(name))
print(name)



