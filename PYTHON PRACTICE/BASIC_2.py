# math operators

print(15+6)
print(15-6)
print(15*5)
print(15/6)
print(15//6) #floor
print(15%6) #modulo
print(5**3) # power

# alt + shift + down arrow --> replicate line
# ctrl + / to enter #

a = "1" # working as a string in ""
b = "2"
print(a+b) 

a=1
b=2
print(a+b)


# DATA TYPE CONVERSION & EXPLICIT TYPE CASTING
a = "1"# string
b = "5" # string
print(a+b)
print(int(a)+int(b))

# IMPLICIT TYPE CASTING
a=1
b=1.4
c=a+b
print(a, type(a))
print(b, type(b))
print(c, type(c))

a=1.0
b=5.0
c=a+b
print(a, type(a))
print(b, type(b))
print(c, type(c))



a=1
b=5.0
c=a+b
print(a, type(a))
print(b, type(b))
print(c, type(c)) # datatype in python do not have the same level, i.e. ordering of the data type is not the same in python. Some of the data types have higher order & some of have lower order
# While performing any operation on variables of different datatypes in python, lower data type will change into higher data type automatically, this is called implicit typecasting.


