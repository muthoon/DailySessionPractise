# String manipulation is changing/modifying string output
# String slicing and String manipulation are same


str_var = 'hello,hi!how are you doing?' # -> Every new variable gets a memory allocation along with address
print(len(str_var))  # len() is used to find the length of the variable

# when assigning positions it starts from 0,1,2,3
print(str_var[0])
print(str_var[7])

str_var_one = 'hello,hi!how are you'
print(str_var_one[0])
print(str_var_one[len(str_var_one)-1])  # str_var_one[25]


# string slicing is declared using [start:stop:step]

print(str_var[0:])
print(str_var[9:])
print(str_var[9:20]) # starting position gets printed but stopping position is not
print(str_var[0::2])



str_varone = 'Muthoon'
print(str_varone)
