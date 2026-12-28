# 1. Datetypes
print(type(12)) # <class 'int'>
print(type("12")) # <class 'str'>
print(type(12.5)) # <class 'float'>

# 2. Handling int from input
print(input("Give a number: ")*2) # The number is of str type, so the operation dublicate the string by 2.
print(int(input("Give a number: "))*2) # Now the captured number is converted to int and get doubled

# 3. Variables swap (tuple unpacking)
a = 1
b = 2

a, b = b, a
