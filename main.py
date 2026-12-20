# first program in python

print("hello i am learning python")


# variables in python

# . in python variables are used to store data values. A variable is created the moment you first assign a value to it.

a = "apple"
b = 12

# Naming Conventions

# 1. Variables should be in lowercase
# 2. Use underscores to separate words
# 3. Avoid using reserved keywords
# 4. Be descriptive with variable names

one = "payal"
oneName ="payal"
One_name ="bisen"
OneName ="naam"


# what is a data type in python
# data types are types of values that can be stored in variables. Python has several built-in data types, including:
# 1. int (integer)
# 2. float (floating-point number)
# 3. str (string)
# 4. bool (boolean)

a1 = -23
b1 =23.4
c1 =14/3
v1 = 23j


print(type(c1))
print(type(a1))
print(type(v1))


s = 'pallu'
print(type(s))
 
 
t = True
print(type(t))


t = "True"
print(type(t))


# String

a2 = "A"
print(ord(a2))

b2 = "z"
print(ord(b2))


# slice method in python

a3= "hello Student"

print(a3[0:5])




# Type Conversion
# ek data type ko dusre data tpy me convert krna



a4 = 12
a4 = str(a4)
print(a4)


a5 = "12"
a5 = int(a5)
print(a5)


a6 = 23
print(bool(a6))

a7= 0.0
print(bool(a7))

a8 = 0
print(bool(a8))


a9 =  " "
print(bool(a9))

# types of type conversion in python
# 1. Implicit Type Conversion (Type Casting)
# 2. Explicit Type Conversion (Type Casting)


# implicit type converstion is done by python automatically when we perform operations on different data types. For example, if we add an integer and a float, python will automatically convert the integer to a float before performing the operation.

# Explicit type conversion is done by the programmer using built-in functions like int(), float(), str(), etc. For example, if we want to convert a string to an integer, we can use the int() function.


