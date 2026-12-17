# import this
# from re import match
from module_1.main import runCalculator
# import module_1.main
# import module_1.main as module1Calculator



# 1. Python works out the type for you, and a name can later point to a different type.
## here we cchange the type of variable x from int to str and print its value and type after each change and it doesnt give any error because python is dynamically typed language and we can change the type of variable at any time and it will not give any error
x = 10
# print("x ==>>", x) ## <class 'int'>
# print("x ==>>", type(x)) ## <class 'int'>
x = "Hardik"
# print("x ==>>", x)
# print("x ==>>", type(x)) ## <class 'str'>


# 2. Unchangeable (immutable) values: "changing" one really makes the name point to a new value.
a = 10
b = a
a = 20
# print("b ==>>", b) ## b ==>> 10 because b is pointing to the value of a at the time of assignment and when we change the value of a it does not affect the value of b because b is pointing to the value of a at the time of assignment and not to the variable a itself


# 3. Changeable (mutable) values: two names can share the same object. This surprises many beginners.
a = [1, 2, 3]
b = a
c = a.copy()   # a separate copy
a.append(4)
# print("b ==>>", b) ## b ==>> [1, 2, 3, 4] because b is pointing to the same list object as a and when we modify the list through a, the changes are reflected in b as well

# print("c ==>>", c) ## c ==>> [1, 2, 3, 4] because c is a separate copy of a


# 4. You can assign several at once.
x, y, z = 10, 20, 30 # a=10, b=20, c=30

x, y = 1, 2 # multiple assignment
# print("x ==>>", x) ## x ==>> 2
# print("y ==>>", y) ## y ==>> 1
x, y = y, x     # swap
a = b = c = 0 # assigning same value to multiple variables
# print("x ==>>", x) ## x ==>> 2
# print("y ==>>", y) ## y ==>> 1
# print("a ==>>", a) ## a ==>> 0
# print("b ==>>", b) ## b ==>> 0
# print("c ==>>", c) ## c ==>> 0


# what is the type conversion and type casting in python? type conversion is when python automatically converts a variable from one type to another based on the operation being performed. type casting is when we explicitly convert a variable from one type to another using functions like int(), float(), str() etc.


# what is the type conversion? example of type conversion in python is when we add an int and a float, python automatically converts the int to float and returns the result as float. example:
# Implicit conversion is done by Python automatically:
3 + 2.0      # 5.0  (int becomes float)
True + 1     # 2    (True counts as 1)
# "5" + 1      # TypeError: Python won't guess here


# what is type casting? example of type casting in python is when we explicitly convert a variable from one type to another using functions like int(), float(), str() etc. example:
# Explicit conversion (casting) is done by you:
int("  42 ")    # 42
int(-3.9)       # -3    (cuts off the decimal, no rounding)
# int("3.9")      # ValueError (use float("3.9") first)
float("5")      # 5.0
str(10)         # "10"
bool("")        # False
bool("False")   # True  (any non-empty text is True)
list("abc")     # ['a', 'b', 'c']








# 6. You can convert between types.
# python
a = int("7")     # 7
b = str(7)       # "7"
c = float("2.5") # 2.5

# print("a = = >", a) #7
# print("b = = >", b) #7
# print("c = = >", c) #2.5

d = a * c # how does this work? a is int and c is float so python automatically converts a to float and then multiplies it with c and returns the result as float
# is this type conversion? yes this is type conversion because we are converting a from int to float and then multiplying it with c which is float and returning the result as float
# so what is type casting? type casting is when we explicitly convert a variable from one type to another using functions like int(), float(), str() etc. and type conversion is when python automatically converts a variable from one type to another based on the operation being performed.
# print("d = = >", d) #17.5











age = 24

# print("age ==>>", age)

# print(type(age))# <class 'int'>


# age = float(age)

# print("age ==>>", age)# age ==>> 24.0

# print(type(age))# <class 'float'>


def add(x:int, y:int) -> int:
    return x + y

def add(x:int, y:int) -> int:
    return x + y

def add(x:int, y:int) -> int:
    x = x + add.x # why we are not using self or this because we are not using class here and we are using function here and we can add attributes to function in python because functions are first class objects in python and we can add attributes to them just like we can add attributes to any other object in python
    y = y + add.y
    return lambda a : a + x + y

add.x = 5.4 ## here we are adding attributes to the function add which is possible in python because functions are first class objects in python and we can add attributes to them just like we can add attributes to any other object in python
add.y = 3.4
add.name = "hardik"

# print("add = = >>", add(10, 20)(50))
# print("type = =>", type(add))
# print("add.x = = >>", add.x)
# print("add.y = = >>", add.y)
# print("add.name = = >>", add.name)


# Two add functions: the second replaces the first.
# add.x, add.y, add.name: these are attributes stored on the function object. Your comment is right: there's no class instance, so there's no self. You use the function's name.
# Order: add.x is read when add is called, not when it's defined, so setting it after the def works.

# add(10, 20)(50) runs like this:

# x = 10 + 5.4, which is 15.4
# y = 20 + 3.4, which is 23.4
# add returns a lambda (a small unnamed function) that remembers x and y. This is called a closure.
# The lambda gets a = 50 and returns 50 + 15.4 + 23.4.

# With the prints uncommented, you get:

# add = = >> 88.80000000000001
# type = => <class 'function'>
# add.x = = >> 5.4
# add.y = = >> 3.4
# add.name = = >> hardik

# The long decimal happens because floats are stored in binary and can't hold most decimals exactly.

# One fix: -> int is wrong, because add returns a function. Type hints aren't enforced, so it still runs. This is more accurate:

# from typing import Callable
# def add(x: int, y: int) -> Callable[[float], float]:









def isEven(n:int)->bool:
    if n%2 == 0:
        return 1
    else:
        return 0

# print("isEven(10) = = >>", isEven(10))
# print("isEven(11) = = >>", isEven(11))
# print("isEven('11') = = >>", isEven(float("11")))
# print("type = = >>", type(isEven))


x = 20

def update():
    x = 40
    y = 50
    print("y inside update function = = >", y)
    print("x inside update function = = >", x)

# print("x = = >", x)
# update()
# print("x = = >", x)
# print("y = = >", y)# NameError: name 'y' is not defined as y is local variable for update function

def update():
    global x
    global y
    x = 40
    y = 50
    print("y inside update function = = >", y)
    print("x inside update function = = >", x)


# print("x = = >", x)
# update()# now this will update x globally because of using global keyword 
# print("x = = >", x)
# print("y = = >", y)# now this will take value from y = 50 because of using global keyword in side update function



def outer():
    x = 10

    def inner():
        # nonlocal x
        # x = 20
        # print("x inside inner function = = >", x)
        def inner2():
            nonlocal x
            x = 30
            print("x inside inner2 function = = >", x)

            def inner3():
                nonlocal x
                x = 40
                print("x inside inner3 function = = >", x)
            inner3()
        inner2()

    inner()
    print(x)

# outer()  # 20

# print()

# runCalculator()
# module_1.main.runCalculator()
# module1Calculator.runCalculator()

# 5. Where you create a variable decides where you can use it (scope).
# python
city = "Pune"          # global: usable everywhere in the file

def greet():
    msg = "Hi"         # local: only inside this function
    print(msg, city)

# greet()


# JS like currying in python


def addNumber(x=None):
    # print("type of x =>>",type(x))
    # print("type of x =>>",x == None)
    
    return lambda y=None : addNumber(x+y) if y is not None else x


# print("addNumber(10)(20) = = >", addNumber(10)(20)())  # 10 + 20 = 30
# print("addNumber(10)(20)(30) = = >", addNumber(10)(20)(30)())  # 10 + 20 + 30 = 60
# print("addNumber(10)(20)(30)(40) = = >", addNumber(10)(20)(30)(40)())  # 10 + 20 + 30 + 40 = 100


def findDayInWeek(dayNumb):
    # days = {
    #     1: "Monday",
    #     2: "Tuesday",
    #     3: "Wednesday",
    #     4: "Thursday",
    #     5: "Friday",
    #     6: "Saturday",
    #     7: "Sunday"
    # }
    # return days.get(dayNumb, "Invalid day")
    # print("days = = >", type(days))
    if dayNumb == 7:
        return "Sunday"
    elif dayNumb == 6:
        return "Saturday"
    elif dayNumb == 5:
        return "Friday"
    elif dayNumb == 4:
        return "Thursday"
    elif dayNumb == 3:
        return "Wednesday"
    elif dayNumb == 2:
        return "Tuesday"
    elif dayNumb == 1:
        return "Monday"
    else:
        return "this could be other day"


# print("findDayInWeek(1) = = >", findDayInWeek(1))
# print("findDayInWeek(7) = = >", findDayInWeek(7))
# print("findDayInWeek(8) = = >", findDayInWeek(8))







from typing import Final

PI: Final[float] = 3.14159 ## even after declering PI as Final we can change its value but it will give warning in IDE that this variable is Final and should not be changed
# print("PI = = >", PI) # 3.14159
PI = 5.55 ## even after declering PI as Final we can change its value but it will give warning in IDE that this variable is Final and should not be changed
# print("PI = = >", PI) # 5.55


# 3. The "this" keyword

# I'm assuming you mean this, as in other languages. Python has no this keyword. Inside a class, the current object is passed as the first parameter, named self by convention:

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hi", self.name)

Person("Hardik").greet()   # Hi Hardik

# self isn't a keyword either; another name works, but stick with self. (import this is something else: it prints "The Zen of Python".)


# **********************************************************************************
# **********************************************************************************
# **********************************************************************************


# Operators

# 1. Arithmetic operators
# Examples use a = 7 and b = 2.
a = 7
b = 2

print("a = = >", a)  # 7
print("b = = >", b)  # 2
print("a + b = = >", a + b)  # 9   +	Add
print("a - b = = >", a - b)  # 5  -	Subtract
print("a * b = = >", a * b)  # 14  *	Multiply
print("a / b = = >", a / b)  # 3.5  /	Divide
print("a // b = = >", a // b)  # 3  //	Floor Division
print("a % b = = >", a % b)  # 1  %	Modulus
print("a ** b = = >", a ** b)  # 49  **	Exponentiation

# Rounding down matters with negatives: -7 // 2 is -4, not -3.
print("-7 // 2 = = >", -7 // 2)  # -4


# 2. Comparison (relational) operators
# These give True or False.


a = 7
b = 2

print("a == b = = >", a == b)  # False  ==	Equal
print("a != b = = >", a != b)  # True  !=	Not equal
print("a > b = = >", a > b)  # True  >	Greater
print("a < b = = >", a < b)  # False  <	Less
print("a >= b = = >", a >= b)  # True  >=	Greater or equal
print("a <= b = = >", a <= b)  # False  <=	Less or equal

# You can chain them: 1 < a < 10 is True.
print("1 < a < 10 = = >", 1 < a < 10)  # True


# 3. Logical operators
print("a and b = = >", a and b)  # 2  and	True if both are true
print("a or b = = >", a or b)  # 7  or	True if either is true
print("not a = = >", not a)  # False  not	Negation

# and and or return one of the values, not always True or False:
print("0 or 'guest' = = >", 0 or "guest")    # 'guest'
print("5 and 10 = = >", 5 and 10)        # 10

# They also stop early: in False and something, something never runs.



# 4. Assignment operators

# Operator	Same as
# x = 5	    Give x the value 5
# x += 2	x = x + 2
# x -= 2	x = x - 2
# x *= 2	x = x * 2
# x /= 2	x = x / 2
# x //= 2	x = x // 2
# x %= 2	x = x % 2
# x **= 2	x = x ** 2
# x &= 2	x = x & 2
# x |= 2	x = x | 2
# x ^= 2	x = x ^ 2
# x >>= 2	x = x >> 2
# x <<= 2	x = x << 2


