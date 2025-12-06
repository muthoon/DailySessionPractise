# variable is a object created by the user that contain a value

# String data type

empty_var = ""
print(type(empty_var))
print(empty_var)

my_var = "Hello World"
print(type(my_var))
print(my_var)

my_var = 2
new_var = 3
print(f"my_var is a variable, it's a object created to contain a value:{my_var}")
print("my_var is a variable that is having value as", my_var,new_var)
print(f"my_var is a variable that is having value as {my_var} and new_var is having value as {new_var}")

# Number data type contains
# int
# float
# bool
# complex numbers

a = 10
print(type(a))

b = 10.0
print(type(b))

c = 2 + 3j
print(type(c))



d = True # True contains value as 1 and False is having predefined value as 0
print(a + d)

# List data type in python which contains an array of elements
# List are mutable in nature and declared using '[]'
# List item are printed in the order they are created

new_list = []
print(type(new_list))
print(new_list)

new_list = ['hello',1,'hi',2,True]
print(new_list)

new_list = [type('hello'),type(1),type('hi'),type(2),type(True)]
print(new_list)


# Tuple is a data type in pyton which contains as array of elements
# Tuple are immutable in nature and declared using '()'
# Tuple items are printed in the order they are created

new_tuple = ()
print(type(new_tuple))
print(new_tuple)

new_tuple = ('hello',1,'hi',2,True)
print(new_tuple)

# Dictionary is a data type in pyton which contains as array of elements
# Seperated by ',' Dictionary are mutable in nature
# Dictionary contains key and values
# Declared using '{}'
# Dictionary items are created in the order they are created

new_dict = {}
print(type(new_dict))
print(new_dict)

new_dict = {1:'hello',2:'hi',3:True,4:False,5:True}
print(new_dict)


# Set is a data type in pyton which contains an array of elements, seperated by ','
# Set is mutable in nature and Set is declared using '{}'
# Set removes duplicates
# Set items are printed in a random order

new_set = {}
print(type(new_set))
print(new_set)

new_set = {'hello','hi',1,2,'hello','hi',1,2,True}
print(new_set)


