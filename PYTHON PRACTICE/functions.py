# definde a basic function
def funct1():
    print("I am a function")


# function tat takes arguments
def func2(arg1, arg2):
    print(arg1, " ", arg2)


# define a function that returns a value
def cube(X):
    return X * X * X


# funtion with default value for an argument
def power(num, x=1):
    result=1;
    for i in range(x):
        result=  result*num 
        return result

# funct1()
# print(funct1())
# funct1(())

# for printing below must cooment above 3 lines
# func2(10,20)
# print(func2(10,20))


# print(cube(3))


print(power(2))
print(power(3,2))