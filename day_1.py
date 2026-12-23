# import this
# from re import match
from module_1.main import runCalculator
import json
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

# Person("Hardik").greet()   # Hi Hardik

# self isn't a keyword either; another name works, but stick with self. (import this is something else: it prints "The Zen of Python".)


# **********************************************************************************
# **********************************************************************************
# **********************************************************************************


# Operators

# 1. Arithmetic operators
# Examples use a = 7 and b = 2.
a = 7
b = 2

# print("a = = >", a)  # 7
# print("b = = >", b)  # 2
# print("a + b = = >", a + b)  # 9   +	Add
# print("a - b = = >", a - b)  # 5  -	Subtract
# print("a * b = = >", a * b)  # 14  *	Multiply
# print("a / b = = >", a / b)  # 3.5  /	Divide
# print("a // b = = >", a // b)  # 3  //	Floor Division
# print("a % b = = >", a % b)  # 1  %	Modulus
# print("a ** b = = >", a ** b)  # 49  **	Exponentiation

# Rounding down matters with negatives: -7 // 2 is -4, not -3.
# print("-7 // 2 = = >", -7 // 2)  # -4


# 2. Comparison (relational) operators
# These give True or False.


a = 7
b = 2

# print("a == b = = >", a == b)  # False  ==	Equal
# print("a != b = = >", a != b)  # True  !=	Not equal
# print("a > b = = >", a > b)  # True  >	Greater
# print("a < b = = >", a < b)  # False  <	Less
# print("a >= b = = >", a >= b)  # True  >=	Greater or equal
# print("a <= b = = >", a <= b)  # False  <=	Less or equal

# You can chain them: 1 < a < 10 is True.
# print("1 < a < 10 = = >", 1 < a < 10)  # True


# 3. Logical operators
# print("a and b = = >", a and b)  # 2  and	True if both are true
# print("a or b = = >", a or b)  # 7  or	True if either is true
# print("not a = = >", not a)  # False  not	Negation

# and and or return one of the values, not always True or False:
# print("0 or 'guest' = = >", 0 or "guest")    # 'guest'
# print("5 and 10 = = >", 5 and 10)        # 10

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

# There is also := (the "walrus"), which assigns inside an expression: if (n := len("hello")) > 3: print(n).


# Python has no ++ or --; use 
x += 1

# Other operators
# Identity: is, is not check whether two names point to the same object.
# Membership: in, not in, as in "a" in "cat" → True.
# Bitwise: &, |, ^, ~, <<, >> work on binary digits. You can leave these for later.


# Practice
# Guess the output before running it:

x = 10 # 10
x += 5 # 15
x //= 4 # 3
# print(x, x % 2 == 0, x > 2 and x < 5) # 3, false, true



# Bitwise operators work on the binary form of whole numbers, one bit (0 or 1) at a time.

# print(bin(5))   # '0b101'
# print(bin(3))   # '0b11'




# The six operators
# With a = 5 (0101) and b = 3 (0011):

a = 5 # 0101
b = 6 # 0110


# & is Python’s bitwise AND operator. It compares the binary 
# digits of the two integers, keeping a 1 only where both digits are 1:
# 5 = 0101
# 6 = 0110
#     ----
#     0100 = 4

# & (AND)
# print("a & b = = >", a & b)  # 4  &	Bitwise AND




a = 5 # 0101
b = 6 # 0110

# | is Python’s bitwise OR operator. It compares the binary 
# digits and gives a 1 wherever either digit is 1:

# 5 = 0101
# 6 = 0110
#     ----
#     0111 = 7

# | (OR)
# print("a | b = = >", a | b)  # 7  |	Bitwise OR





# ^ (XOR)
a = 5 # 0101
b = 6 # 0110

# ^ is Python’s bitwise XOR operator. It gives a 1 wherever
#  the two binary digits are different:
# 5 = 0101
# 6 = 0110
#     ----
#     0011 = 3

# print("a ^ b = = >", a ^ b)  # 3  ^	Bitwise XOR



# ~ (NOT)
a = 5 # 0101

# ~ is Python’s bitwise NOT operator. It flips every bit. 
# For integers, Python represents the result using signed, two’s-complement behavior:

#  5 = ...00000101
# ~5 = ...11111010  = -6
# print("~ a = = >", ~a)  # -6  ~	Bitwise NOT

# useful rule
# print("~ a == -a - 1:", ~a == -a - 1)  # True




# << (left shift)
a = 5 # 0101

# << is Python’s bitwise left-shift operator. It moves the bits to the 
# left by the specified number of places, filling the right with zeros:

# 5      = 0101
# 5 << 1 = 1010 = 10
# So a << 1 evaluates to 10. For this positive number, 
# shifting left once is equivalent to multiplying by 2.
# print("a << 1 = = >", a << 1)  # 10  <<	Bitwise left shift
# print("a << 2 = = >", a << 2)  # 20  <<	Bitwise left shift
# print("a << 3 = = >", a << 3)  # 40  <<	Bitwise left shift




# >> (right shift)
a = 9 # 1001

# >> is Python’s bitwise right-shift operator. It moves the bits to the 
# right by the specified number of places:
# 9      = 1001
# 9 >> 1 = 0100 = 4

# print("a >> 1 = = >", a >> 1)  # 4  >>	Bitwise right shift
# print("a >> 2 = = >", a >> 2)  # 2  >>	Bitwise right shift
# print("a >> 3 = = >", a >> 3)  # 1  >>	Bitwise right shift
# print("a >> 4 = = >", a >> 4)  # 0  >>	Bitwise right shift

# So a >> 1 evaluates to 4. For a positive integer, shifting right once 
# is equivalent to integer division by 2, rounding down.


# How they behave
# ~x is always -x - 1. Python treats negative numbers as if 
# they had endless leading 1s (two's complement), so flipping 5 gives -6.

# Shifts multiply or divide by powers of 2.

# print("5 << 2  ==>", 5 << 2)    # 20   (5 * 4)
# print("20 >> 2 ==>", 20 >> 2)   # 5    (20 // 4)
# print("-5 >> 1 ==>", -5 >> 1)   # -3   (rounds down)
# print("5 << -1 ==>", 5 << -1)   # ValueError: negative shift count



# Integers don't overflow, so 1 << 100 works fine.

# Floats and strings don't work: 5.0 & 3 raises TypeError.
# print("5.0 & 3 ==>", 5.0 & 3)   # TypeError: unsupported operand type(s) for &: 'float' and 'int'



# Some types use the same symbols:
# print("True & False ==>", True & False)          # False
# print("{1, 2} & {2, 3} ==>", {1, 2} & {2, 3})    # {2}        common items
# print("{1, 2} | {2, 3} ==>", {1, 2} | {2, 3})    # {1, 2, 3}  all items
# why this is bihaving like this 
#  ==>> In Python, & and | have meanings that depend on the operand types. 
# With sets, they perform set operations rather than bitwise operations:
# - & means intersection: items that appear in both sets.
# - | means union: items that appear in either set. Sets keep each item only once.
# so {1, 2} & {2, 3}  # {2}
#    {1, 2} | {2, 3}  # {1, 2, 3}
# The same operations can be written as {1, 2}.intersection({2, 3}) and 
# {1, 2}.union({2, 3}). Set display order isn’t guaranteed.
# & is not and. 5 & 3 is 1, but 5 and 3 is 3.





# n & 1            # 1 if n is odd, 0 if even
# The first line, n & 1, checks the last bit: it’s 1 for odd numbers and
#  0 for even numbers.




# READ, WRITE = 1, 2
# perm = READ | WRITE          # turn both on
# print(bool(perm & WRITE))    # True, check one
# perm &= ~WRITE               # turn one off

# what above steps d0

# This uses bit flags: each permission gets its own bit, 
# so flags can be combined and checked efficiently.
# READ, WRITE = 1, 2


# In binary, READ is 01 and WRITE is 10. Because they use different bits, 
# they can be combined with OR:
# perm = READ | WRITE   # 01 | 10 = 11 (both permissions enabled)

# To check whether WRITE is enabled, AND the permissions with the WRITE flag:
# perm & WRITE          # 11 & 10 = 10
# bool(perm & WRITE)    # True, because the result is nonzero

# This turns off only the WRITE bit:
# perm &= ~WRITE        # equivalent to: perm = perm & ~WRITE

# Afterward, perm is 01 (READ only). ~WRITE flips the bits, 
# and the AND preserves the other permission while clearing WRITE.



# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************




# Control Flow: if, elif, else statements. or any other thing related to this in python


# 1. if, elif, else
# age = int(input("Enter your age: "))
# hardik := 24 # using walrus operator to assign value 
# to variable age and print it at the same time
# so is that can be available in any scope? yes it can be available in any scope 
# because it is assigned to a variable and variable can be accessed in any scope 
# but if we use it inside a function then it will be available only inside that 
# function and not outside of it because it is local variable 
# and local variable can be accessed only inside that function and not outside of it


# if age < 13:
#     print("child.")
# elif age < 20:
#     print("teen.")
# else:
#     print("you are now in adulthood.")



# myRandomDo = True
# if myRandomDo:
#     print("myRandomDo is True")

if True:
    myRandomDo = True
    (AZAKALA := 99)
    # print("AZAKALA in = = >", AZAKALA) # 99

# print("myRandomDo in = = >", myRandomDo) # True
# print("AZAKALA out = = >", AZAKALA)



# 2. What counts as true (truthiness)
# The condition doesn't have to be True or False.


# Counts as False
0, 0.0, "", [], (), {}, set(), None, False


# Type                              How truthiness is determined
# list, tuple, str, bytes, range    Length (__len__)
# dict, set, frozenset              Number of items (__len__)
# int, float, complex               Zero is false; nonzero is true
# None                              Always false
# Most other objects                Usually true, unless they define __bool__ or __len__, 
#                                   True, unless they define truthiness behavior



# You can check the list case directly:
# print(hasattr(list, "__bool__"))  # False
# print(hasattr(list, "__len__"))   # True

# For your own classes, you can define the behavior with __bool__ or __len__. 
# If both are defined, __bool__ takes precedence.

# For a truth test such as if value:, Python follows this order:

# - Call value.__bool__() if the type defines it. It must return True or False.
# - Otherwise, call value.__len__(). A length of 0 is false; a nonzero length is true.
# - If neither method is defined, the object is considered true.

# if []:
#     print("nonempty")
# else:
    # print("empty")  # runs


name = ""



# if not name: # this works as falsy value
    # print("Name is empty.")



item = []
# if not item: # this works as falsy value
    # print("Item list is empty.")

item = [1, 2, 3]
# print("item.__len__() ==>>", item.__len__(), "items.")

# if item: # this works as truthy value
#     print(f"Item list has {len(item)} items.")

# print("3 < 5 ==>>",3 < 5) # works: numbers have ordering"
# print('"apple" < "pear" ==>>', "apple" < "pear")   # works: strings compare lexicographically
# print("[1, 2] < [1, 3] ==>>", [1, 2] < [1, 3])    # works: lists compare lexicographically
# # print("3 < 'apple' ==>>", 3 < "apple") # TypeError: these types have no compatible ordering
# print("2.__lt__(3) ==>>", (2).__lt__(3))  # True
# print("2.__le__(3) ==>>", int(2).__le__(3)) # True
# print("3.__gt__(3) ==>>", (3).__gt__(3)) # False
# print("3.__ge__(3) ==>>", (3).__ge__(3)) # True``
# print("a.__lt__(b) ==>>", "a".__lt__("b")) # True
# print("[1, 2].__lt__([1, 3]) ==>>", [1, 2].__lt__([1, 3])) # True
# print("None < 1 ==>>", None < 1) # TypeError: '<' not supported between instances of 
# 'NoneType' and 'int'

# 3. Combining conditions
# if age >= 18 and has_id:
#     print("Allowed")

# if 13 <= age < 20:     # chained comparison
# Python treats this like: 13 <= age and age < 20
    # print("Teenager")

# if x in (1, 2, 3):     # membership
#     # print("Small number")


# true ? print("yes") : print("no")  # SyntaxError: invalid syntax
# Ternary operator (conditional expression)
result = "yes" if True else "no"
# print(result)  # Output: yes


# if True:
#     pass
    # print("pass This is a placeholder for future code.")
# else:
    # print("This code will never run.")




command = "stop"

# match command:
#     case "start":
#         print("Starting")
#     case "stop" | "quit":
#         print("Stopping")
#     case _:
#         print("Unknown")   # _ is the default



# point = (1, 3)
# match point:
#     case (0, 0): # (0, 0) maches to point (0, 0)
#         print("Origin")
#     case (n, 0): # (n, 0) matches any point on the x-axis
#         print("On the x-axis at", n)
#     case (j, k) if j == k: # (j, k) matches any point where j == k
#         print("Diagonal")
#     # case (x, y): # (x, y) matches any point
#     #     print("Point at", x, y)
#     case _: # _ matches anything
#         print("Unknown point")

user = {"name": "Alice", "age": 30, "city": "New York"}
# match user:
#     case {"name": name, "age": age}:
#         print(f"User {name} is {age} years old.")
#     case _:
#         print("Unknown user")




# 8. Other control flow tools

# Loops are also part of control flow. These are a preview for later.


# for i in range(3):        # repeat a set number of times
#     print(i)

n = 3
# while n > 0:              # repeat while a condition is true
#     # print(n)
#     n -= 1

myArr = ["a", "b", "c"]
# for item in myArr:  # iterate over a collection or array
    # print(item)

myDict = {"x": 1, "y": 2, "z": 3}
# for key, value in myDict.items():  # iterate over a dictionary
    # print(f"{key}: {value}")

# myDict = {"x": 1, "y": 2, "z": 3}
# for k in myDict:  # iterate over a dictionarys keys
#     print(f"{k}: {myDict[k]}")

# myDict = {"x": 1, "y": 2, "z": 3}
# for k in iter(myDict):  # iterate over a dictionarys keys
#     print(f"{k}: {myDict[k]}")


# myStr = "Hello"
# for char in myStr:  # iterate over a string
#     print("char ==>>", char)


# myTuple = (1, 2, 3)
# for item in myTuple:  # iterate over a tuple
#     print("tuple item ==>>", item)


# for i in range(5):
#     if i == 2: # so this will skip iteration when i is 2 and directly jump over next iteration.
#         continue  # skip the rest of this loop iteration
#     if i == 4: # so this will break the loop when i is 4 and exit the loop entirely even skip the print statements as well.
#         break     # exit the loop entirely
#     print(i)


# for i in range(2):
#     if i == 2: # so this will skip iteration when i is 2 and directly jump over next iteration.
#         continue  # skip the rest of this loop iteration
#     print(i)
# else:
#     print("Loop completed without break.") # this will run because loop is not broken and it will run after the loop is completed


# while False: # this is infinite loop because condition is always false and it will never break the loop so it will run forever unless we break the loop
#     print("This will run forever unless we break the loop.")
# else:
#     print("inside else block of while loop") # this will never run because while loop is infinite loop and we are not breaking it so else block will never run



# What range() does
# range() produces a sequence of whole numbers to loop over. 
# It doesn't build a full list; it makes each number when needed,
# so even range(1_000_000) uses almost no memory.

# range(stop)               # 0 up to stop-1
# range(start, stop)        # start up to stop-1
# range(start, stop, step)  # jump by step

# list(range(5))          # [0, 1, 2, 3, 4]
# list(range(2, 6))       # [2, 3, 4, 5]
# list(range(0, 10, 3))   # [0, 3, 6, 9]
# list(range(5, 0, -1))   # [5, 4, 3, 2, 1]  (counting down)


# Key points

# - The stop value is never included: range(5) ends at 4.
# - Only integers work. range(2.5) raises a TypeError.
# - The step can't be 0, and a negative step counts down.
# - If the range is empty (range(5, 2)), the loop doesn't run.
# - You can use len(), indexing, slicing and in on it:


r = range(10)
len(r)      # 10
r[3]        # 3
7 in r      # True



fruits = ["a", "b"] # with this example what I have learned is we need something on 
# which we can iterate over the loop,
# we cannot use number only to iterate over the loop in python because number is not iterable 
# but we can use list, tuple, string, dictionary etc to iterate over the loop because they are iterable.
# for i in range(len(fruits)):      # loop by index (enumerate is usually nicer)
#     print(i, fruits[i])



# ****************************************************************************************
# ****************************************************************************************
# ****************************************************************************************
# ****************************************************************************************
# ****************************************************************************************
# ****************************************************************************************






# 2. Core Data Structures (Intermediate)

# Lists in Python
# defination:- A list is an ordered, changeable (mutable) collection that can 
# hold any mix of types, including duplicates and other lists.

# examples of lists in python 
nums = [10, 20, 30]
mixed = [1, "a", 3.5, True, [1, 2], None]
empty = []

# Ways to create one
list("abc")          # ['a', 'b', 'c']
list(range(4))       # [0, 1, 2, 3]
list((1, 2))         # [1, 2]
[0] * 5              # [0, 0, 0, 0, 0]
"a b c".split()      # ['a', 'b', 'c']

# list is a built-in class, so type([]) gives <class 'list'>.

# 1. Indexing
a = [10, 20, 30, 40]
a[0]     # 10   (first)
a[2]     # 30
a[-1]    # 40   (last)
a[-2]    # 30
# a[10]    # IndexError: list index out of range
# Lists are mutable, so you can assign by index:
a[1] = 99    # [10, 99, 30, 40]



# 2. Slicing: list[start:stop:step]
# The stop index is not included, and every part is optional.
a = [0, 1, 2, 3, 4, 5]
# print("a[1:4] ==>>", a[1:4])      # [1, 2, 3]
# print("a[:3] ==>>", a[:3])       # [0, 1, 2]
# print("a[3:] ==>>>", a[3:])       # [3, 4, 5]
# print("a[::2] ==>>>", a[::2])      # [0, 2, 4]
# print("a[::-1] ==>>", a[::-1])     # [5, 4, 3, 2, 1, 0]  (reversed copy)
# print("a[-3:] ==>>", a[-3:])      # [3, 4, 5]
# print("a[:] ==>>", a[:])        # shallow copy
# print("a[10:20] ==>>", a[10:20])    # []  (slices never raise IndexError)

# Slice assignment can replace, grow or shrink a list:

a = [0, 1, 2, 3, 4]
a[1:3] = ["x"]         # [0, 'x', 3, 4]
# print("list a ==>>", a)

a = [0, 1, 2, 3, 4]
a[1:1] = [7, 8]        # insert without removing
# print("list a ==>>", a) # [0, 7, 8, 1, 2, 3, 4]

a = [0, 1, 2, 3, 4]
a[::2] = [0, 0, 0]     # extended slices need the same length
#  a[::2] = [0, 0, 0, 0, 0]     # extended slices need the same length
#     ~^^^^^
# ValueError: attempt to assign sequence of size 5 to extended slice of size 3
# print("list a ==>>", a) # [0, 1, 0, 3, 0]

a = [0, 1, 2, 3, 4]
del a[1:3]             # delete a range
# print("list a ==>>", a) # [0, 3, 4]




# 3. All list methods
# Method	             What it does	                                        Returns
# append(x)	            Add one item at the end	                                None
# extend(iterable)	    Add every item from an iterable	                        None
# insert(i, x)	        Insert x before index i	                                None
# remove(x)	            Remove the first matching value (ValueError if absent)	None
# pop(i=-1)	            Remove and return the item at i (default: last)	        the item
# clear()	            Remove everything	                                    None
# index(x, start, end)  Index of the first match (ValueError if absent)	        int
# count(x)	            How many times x appears	                            int
# sort(key=None, 
# reverse=False)	    Sort in place	                                        None
# reverse()	            Reverse in place	                                    None
# copy()	            Shallow copy	                                        new list



a = [3, 1, 2]
a.append(4)
# print("a.append(4) ==>>",a)

a.extend([5, 6]) # extend([1,2]) adds 1 and 2 separately
# print("a.extend([5, 6]) ==>>", a)

a.append([7,8]) # append([1,2]) adds the list as one item
# print("a.append([7,8]) ==>>",a)

a.insert(3, "first")
# print("a.insert(0, 'first') ==>>>",a)

popValue = a.pop()              # removes the last item
# print("a.pop() ==>>",popValue)

popValueAtIndex = a.pop(3)             # removes the item at index
# print("a.pop(0) ==>>",popValueAtIndex)

# a.remove(5)          # removes the value 5, removes the first value which match it
# print("a.remove(2) ==>>>",a.remove(5))


# append vs extend: append([1,2]) adds the list as one item, 
# while extend([1,2]) adds 1 and 2 separately.

# Sorting


words = ["banana", "Apple", "cherry", "APple", "apple", "Cherry"]
words.sort()                       # in place; uppercase sorts first
# print("words.sort() ==>>>",words)
words.sort(key=str.lower)          # ignore case
# print("words.sort(key=str.lower) ==>>>",words)
words.sort(key=len, reverse=True)  # by length, longest first
# print("words.sort(key=len, reverse=True) ==>>>",words)
new = sorted(words)                # returns a new list, original unchanged



# A common mistake is a = a.sort(), which sets a to None. 
# Sorting is stable (equal items keep their order), 
# and sorting mixed types such as [1, "a"] raises a TypeError.



# list.sort() has two optional parameters:
# list.sort(*, key=None, reverse=False)
# key: a function applied to each item to get the value used for sorting. 
# It takes one item and should return a value Python can compare 
# with the other returned values.


words.sort(key=len)                  # sort by length
words.sort(key=str.lower)            # sort case-insensitively
words.sort(key=lambda word: word[-1]) # sort by last character

# For multiple criteria, return a tuple:
words.sort(key=lambda word: (len(word), word.lower()))

# reverse: a Boolean; True sorts in descending order.
words.sort(key=len, reverse=True)

# You can’t pass other extra parameters to sort(). 
# It sorts the list in place and returns None.

# Your two calls are sequential: the second sorts by length descending. 
# Because Python’s sort is stable, words with equal lengths keep their 
# relative order from the first sort (str.lower).





# 4. Operators and built-in functions


# print("[1, 2] + [3]         ==>>", [1, 2] + [3])         # [1, 2, 3]   (new list)
# print("[0] * 3              ==>>", [0] * 3)              # [0, 0, 0]
# print("3 in [1, 2, 3]       ==>>", 3 in [1, 2, 3])       # True
# print("[1, 2] == [1, 2]     ==>>", [1, 2] == [1, 2])     # True
# print("[1, 2] < [1, 3]      ==>>", [1, 2] < [1, 3])      # True (compared item by item)


a=[4,5,6,1,2,3,7,8,9]
b=[5,6,7]
c=[True, True, False]
# print("len(a) ==>>", len(a))
# print("min(a) ==>>", min(a))
# print("max(a) ==>>", max(a))
# print("sum(a) ==>>", sum(a))
# print("sorted(a) ==>>", sorted(a))

# z = reversed(a)
# print("reversed(a) ==>>", z) # reversed gives an iterator
# print("any(c) ==>>", any(c))
# print("all(c) ==>>", all(c)) # any/all item truthy
# print("list(enumerate(a)) ==>>", list(enumerate(a))) # [(0, ...), (1, ...)]
# print("list(zip(a, b)) ==>>", list(zip(a, b))) # pairs items

# del removes by position: 
# del a[0]
# del a[1:3] 
# del a # to delete the whole name.



# ********************************************************************************
# ********************************************************************************
# ********************************************************************************
# ********************************************************************************
# ********************************************************************************
# ********************************************************************************
# ********************************************************************************




# 5. List comprehensions

# This is a compact way to build a list.
# [expression for item in iterable if condition]


[x * x for x in range(5)]                   # [0, 1, 4, 9, 16]

# Python gets each value from range(5), binds it to x, calculates x * x, 
# and adds that result to the list. It does this once per value, 
# not by storing all the x values first.

# This comprehension:
squares = [x * x for x in range(5)]

# works roughly like this:
squares = []
for x in range(5):
    squares.append(x * x)

# The order can feel confusing because the result expression (x * x) 
# appears before the for in the comprehension’s syntax. But it’s evaluated 
# only after each x is assigned:
# x = 0 → append 0 * 0
# x = 1 → append 1 * 1
# …and so on.

# So squares becomes [0, 1, 4, 9, 16]. In Python 3, the x used by a comprehension doesn’t remain defined outside it.

[x for x in range(10) if x % 2 == 0]        # [0, 2, 4, 6, 8]
["even" if x % 2 == 0 else "odd" for x in range(3)]   # if/else goes BEFORE for
[(x, y) for x in [1, 2] for y in "ab"]      # nested loops
[n for row in [[1, 2], [3, 4]] for n in row]   # flatten: [1, 2, 3, 4]
[[0] * 3 for _ in range(3)]                 # safe 3x3 grid
# [s.strip() for s in lines]                  # clean up text


# Related forms look the same:
{x for x in "hello"}               # set comprehension
# {k: v for k, v in pairs}           # dict comprehension
(x * x for x in range(5))          # generator: lazy, no list is built
# Don't cram complex logic into one line; a normal loop is clearer.



# 6. Hidden features and gotchas Unpacking

a, b, c = [1, 2, 3] # 1, 2, 3
print("b ==>>", b) # 2
first, *rest = [1, 2, 3, 4]      # rest = [2, 3, 4]
first, *mid, last = [1, 2, 3, 4] # mid = [2, 3]
a, b = b, a                      # swap
print(*[1, 2, 3])                # same as print(1, 2, 3)


# Copying is shallow. Two names can point to the same list:
b = a              # same list, not a copy
# b = a.copy()       # new list (also list(a) or a[:])

# Nested items are still shared; for a fully independent copy use copy.deepcopy:

import copy
b = copy.deepcopy(a)


# The grid trap
grid = [[0] * 3] * 3       # WRONG: all three rows are the same list
grid[0][0] = 1             # every row changes
grid = [[0] * 3 for _ in range(3)]   # correct



# Mutable default arguments

def add(x, items=[]):      # WRONG: the same list is reused between calls
    items.append(x)
    return items

def add(x, items=None):    # correct
    items = items or []


# Don't change a list while looping over it. Loop over a copy or build a new list:
# for x in a[:]: 
#   for x in a[:]:
#              ~^^^
# TypeError: 'int' object is not subscriptable
#     if x < 0:
#         a.remove(x)
# or: a = [x for x in a if x >= 0]




# Lists are not hashable, so they can't be dictionary keys or set members. 
# Use a tuple instead.

# Other useful tricksx``
# a.sort(key=lambda p: p[1])         # sort pairs by second value
# sorted(a, key=lambda p: (p[0], -p[1]))   # multi-level sort
# dict(zip(keys, values))            # two lists to a dict
# ", ".join(["a", "b"])              # list of strings to text
# a.index(x) if x in a else -1       # safe index lookup



# 7. Speed (why it matters)
# Operation	                                Cost
# a[i], append, pop() (end)	                Fast, constant time
# insert(0, x), pop(0), remove, x in a	    Slow for big lists (linear time)

# For many insertions or removals at the front, use collections.deque. 
# For fast membership checks, use a set.



# 8. Related classes
# tuple: like a list but immutable.
# collections.deque: fast adds and removes at both ends.
# array.array: compact list of one numeric type.
# collections.UserList or class MyList(list): build your own list-like class.
# NumPy arrays: used for heavy number crunching (a separate library)..



# Practice
# Given nums = [5, 2, 8, 1, 9, 3], print the largest, the sorted list, and the list reversed.
# Using a list comprehension, make a list of the squares of only the odd numbers from 1 to 10.
# Remove all duplicates from [1, 2, 2, 3, 3, 3] while keeping the order. Hint: list(dict.fromkeys(...)).




# Dictionaries in Python
# A dictionary (dict) stores key-value pairs. You look up a value by its 
# key instead of a position. Since Python 3.7 it also keeps insertion order.

person = {"name": "Hardik", "age": 25, "skills": ["python", "sql"]}
empty = {}


# Ways to create one

dict(name="Asha", age=30)               # keyword arguments
dict([("a", 1), ("b", 2)])              # list of pairs
dict(zip(["a", "b"], [1, 2]))           # two lists
dict.fromkeys(["a", "b"], 0)            # {'a': 0, 'b': 0}
# {k: v for k, v in pairs}                # comprehension




# dict is a built-in class, so type({}) gives <class 'dict'>.

p = {"name": "Hardik", "age": 25}

p["name"]            # 'Hardik'
# p["city"]            # KeyError
#    p["city"]            # KeyError
#     ~^^^^^^^^
# KeyError: 'city'
p.get("city")        # None, no error
p.get("city", "NA")  # 'NA', a default value

p["city"] = "Pune"   # add a new key
p["age"] = 26        # change an existing one
del p["city"]        # delete (KeyError if missing)
"age" in p           # True (checks keys, not values)
len(p)               # number of pairs


k={}
# 3. Looping: keys, values, items.
for k in p: ...                  # keys (the default)
for k in p.keys(): ...           # keys
for v in p.values(): ...         # values
for k, v in p.items(): ...       # both


# These three return views, not lists. A view reflects later changes to the dict:
k = p.keys()
p["new"] = 1
# print(k)            # now includes 'new'

list(p.keys())      # make a real list when you need one



# Views support set-like operations:
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
a.keys() & b.keys()    # {'y'}  common keys
a.keys() - b.keys()    # {'x'}




# Views support set-like operations:
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
a.keys() & b.keys()    # {'y'}  common keys
a.keys() - b.keys()    # {'x'}





# 4. All dictionary methods

# Method	                            What it does	                        Returns
# keys()	                            View of keys	                        view
# values()  	                        View of values	                        view
# items()	                            View of (key, value) pairs	            view
# get(k, default=None)  	            Safe lookup	                            value or default
# setdefault(k, default=None)	        Return the value; if the key is         value
#                                       missing, add it with default	        
# update(other)	                        Merge in another dict or pairs          None
#                                       (overwrites matching keys)	    
# pop(k, default)	                    Remove the key and return its value     value
#                                       (KeyError if missing and no default)    	
# popitem()	                            Remove and return the last inserted     tuple
#                                       pair	    
# clear()	                            Remove everything	                    None
# copy()	                            Shallow copy	                        new dict
# fromkeys(iterable, value=None)	    Class method: new dict from keys	    new dict






d = {"a": 1}
# print("d = {'a': 1}                     ==>>", d)
d.update({"b": 2, "a": 10})     # {'a': 10, 'b': 2}
# print("d.update({'b'': 2, 'a': 10})     ==>>", d)
d.update(c=3)                   # keyword form
# print("d.update(c=3)                    ==>>", d)
# d.setdefault("d", 0)            # adds d: 0
# print("d.setdefault('d', 0)             ==>>", d)
# d.pop("a")                      # 10
# print("d.pop('a')                       ==>>", d.pop("a"))
d.pop("zzz", None)              # None, no error
# print("d.pop('zzz', None)               ==>>", d.pop("zzz", None))

# d.pop("zzz")                    # error
# print("d.pop('zzz')               ==>>", d)
#     d.pop("zzz")              # None, no error
#     ^^^^^^^^^^^^
# KeyError: 'zzz'

# d.popitem()                     # ('d', 0), the last pair
# print("d.popitem()                      ==>>", d.popitem())





# 5. Operators and built-in functions


# print('{"a": 1} | {"b"": 2}         ==>>', {'a': 1} | {'b': 2})       # {'a': 1, 'b': 2}  (Python 3.9+, new dict)
# d |= {"c": 3}
# print('d |= {"c": 3}                ==>>', d)             # in-place merge
# # {**d1, **d2}              # older merge style (later values win)
# print('{"a": 1} == {"a": 1}         ==>>', {"a": 1} == {"a": 1})      # True (order doesn't matter for ==)

# print("len(d)                       ==>>", len(d))
# print("sorted(d)                    ==>>", sorted(d))
# print("d                            ==>>", d)
# print("min(d)                       ==>>", min(d))
# print("max(d)                       ==>>", max(d))
# print("sum(d.values())              ==>>", sum(d.values()))
# print("any(d)                       ==>>", any(d))
# print("all(d)                       ==>>", all(d))
# print("list(d)                      ==>>", list(d))                   # list of keys
# print("dict(sorted(d.items()))      ==>>", dict(sorted(d.items())))   # sort by key


# Sort by value:
sorted(d.items(), key=lambda kv: kv[1], reverse=True)

# **************************************************************************************
# **************************************************************************************


# 6. Nested dictionaries
# A value can itself be a dict (or a list of dicts).


users = {
    "u1": {"name": "Asha", "address": {"city": "Pune", "pin": 411001}},
    "u2": {"name": "Ravi", "address": {"city": "Mumbai", "pin": 400001}},
}

# print("users ==>>", json.dumps(users))


u4ID = "u4"
users[u4ID] = {'name': "Hardik", 'phone': 7498571890}
user4 = users[u4ID]
# print("user4  ==>>", user4)

users["u1"]["address"]["city"]          # 'Pune'
users["u1"]["phone"] = "12345"          # add inside
users["u3"] = {"name": "Neha"}          # add a new inner dict

# print("users ==>>", json.dumps(users))

# for uid, info in users.items():
#     print(uid, info["name"])


# Safe deep lookup (a missing key raises an error otherwise):
users.get("u9", {}).get("address", {}).get("city")   # None, no crash




# Careful with copies: copy() is shallow, so nested dicts are still shared. 
# For an independent copy use copy.deepcopy:



# import copy
# clone = copy.deepcopy(users)



# Dictionaries of lists are common too:
groups = {"a": [1, 2], "b": [3]}
groups["a"].append(9)




# 7. Dictionary comprehensions
# print("{x: x * x for x in range(4)}             ==>>", {x: x * x for x in range(4)})                    # {0: 0, 1: 1, 2: 4, 3: 9}
# print('{k: v for k, v in d.items() if v > 1}    ==>>', {k: v for k, v in d.items() if v > 1})           # filter
# print('{v: k for k, v in d.items()}             ==>>', {v: k for k, v in d.items()})                    # swap keys and values
# print('{w: len(w) for w in ["hi", "python"]}    ==>>', {w: len(w) for w in ["hi", "python"]})           # word lengths





# 8. Hidden features and gotchas


# Counting items
counts = {}
for ch in "hello":
    counts[ch] = counts.get(ch, 0) + 1
# {'h': 1, 'e': 1, 'l': 2, 'o': 1}


# Grouping items
groups = {}
for w in ["apple", "avocado", "banana"]:
    groups.setdefault(w[0], []).append(w)
# {'a': ['apple', 'avocado'], 'b': ['banana']}




# Don't change a dict's size while looping over it. This raises RuntimeError:
# for k in d:
#     del d[k]                  # error

for k in list(d):             # loop over a copy of the keys
    del d[k]                  # safe



# Unpacking into function arguments
def greet(name, age): ...
greet(**{"name": "Asha", "age": 30})


# Mutable default value trap with fromkeys
d = dict.fromkeys(["a", "b"], [])   # both keys share ONE list
d["a"].append(1)                    # changes both
d = {k: [] for k in ["a", "b"]}     # correct





# Dicts are very fast: lookup, add and delete by key are constant time on average, 
# which makes key in d much faster than x in list.



# Other tricks

# dict(zip(keys, values))                # two lists to dict
"name" in p and p["name"]                # check before access
if (v := p.get("age")) is not None: ...  # check and use




# 9. Related classes


# Class                     Use
# collections.defaultdict	Missing keys get a default automatically: defaultdict(list), defaultdict(int)
# collections.Counter	    Counts items: Counter("hello"), .most_common(2)
# collections.OrderedDict	Old-style ordered dict; has move_to_end() and order-sensitive ==
# collections.ChainMap	    Looks up several dicts as one
# collections.UserDict or
# class MyDict(dict)	    Build your own dict-like class
# types.MappingProxyType	Read-only view of a dict
# json module	            json.dumps(d) turns a dict into text; json.loads(s) turns it back




from collections import defaultdict, Counter

dd = defaultdict(list)
dd["a"].append(1)             # no KeyError

Counter("banana")             # Counter({'a': 3, 'n': 2, 'b': 1})





# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************
# *************************************************************************************



# Tuples in Python
# A tuple is an ordered, immutable collection. It's like a list, 
# but you can't change it after you create it.



point = (10, 20)
mixed = (1, "a", 3.5, [1, 2], None)
empty = ()



# Ways to create one
t = (1, 2, 3)
t = 1, 2, 3              # parentheses are optional; the comma makes the tuple
t = tuple([1, 2, 3])     # from any iterable
t = tuple("abc")         # ('a', 'b', 'c')
t = tuple(range(3))      # (0, 1, 2)


# One-item tuple: the trailing comma is required
a = (5)      # int, just 5 in brackets
b = (5,)     # tuple
c = 5,       # tuple


# tuple is a built-in class, so type((1,)) gives <class 'tuple'>.


# 1. Immutability
# You can't add, remove or replace items:
# t = (1, 2, 3)
# t[0] = 99        # TypeError
# t.append(4)      # AttributeError: tuples have no append
# del t[0]         # TypeError


# Immutability applies to the tuple's slots, not to what's inside them. 
# If an item is itself mutable, that item can change:

t = (1, [2, 3])
t[1].append(4)       # works: (1, [2, 3, 4])
# t[1] = [9]           # TypeError: can't replace the slot




# To "change" a tuple, build a new one:
t = (1, 2, 3)
t = t + (4,)         # (1, 2, 3, 4), a new object
t = t[:1] + (99,) + t[2:]   # (1, 99, 3)



# Why use tuples instead of lists?

# They protect data from accidental changes.
# They're hashable (if all items are), so they can be dictionary keys or set members. Lists can't.
# They're slightly faster and use less memory.
# They signal that the data is a fixed record, such as (x, y) or (name, age).




# 2. Indexing and slicing
# These work exactly like lists, but return tuples or items and never modify anything.
t = (10, 20, 30, 40, 50)
t[0]        # 10
t[-1]       # 50
t[1:4]      # (20, 30, 40)
t[::-1]     # (50, 40, 30, 20, 10)
t[:]        # the same tuple
# t[10]       # IndexError




# 3. All tuple methods
# A tuple has only two methods:

# Method	                    What it does
# count(x)	                How many times x appears
# index(x, start, end)	    Index of the first match (ValueError if absent)
t = (1, 2, 2, 3)
t.count(2)      # 2
t.index(3)      # 3




# 4. Operators and built-in functions
(1, 2) + (3,)        # (1, 2, 3)
(0,) * 3             # (0, 0, 0)
2 in (1, 2, 3)       # True
(1, 2) == (1, 2)     # True
(1, 2) < (1, 3)      # True (compared item by item)
# (1, "a") < (1, 2)    # TypeError: can't compare str with int


t = (0, 1, 2, 2, 3)
# print("tuple        ==>>", t)
# print("len(t)       ==>>", len(t))  
# print("min(t)       ==>>", min(t))  
# print("max(t)       ==>>", max(t))  
# print("sum(t)       ==>>", sum(t))
# print("sorted(t)    ==>>", sorted(t))            # returns a LIST
# print("reversed(t)  ==>>", reversed(t))          # iterator
# print("list(t)      ==>>", list(t))              # convert to a list when you need changes
# print("any(t)       ==>>", any(t))  
# print("all(t)       ==>>", all(t))

# sorted(t) returns a list, so wrap it for a tuple: tuple(sorted(t)).






# 5. Tuple packing
# Packing means putting several values into one tuple:

person = "Asha", 30, "Pune"
print(person)            # ('Asha', 30, 'Pune')





# 6. Tuple unpacking
# Unpacking means splitting a tuple into separate variables. The count must match:

name, age, city = person
a, b = 1, 2
# x, y = (1, 2, 3)         # ValueError: too many values



# Swap without a temp variable (it packs, then unpacks):
a, b = b, a




# Star unpacking (*) collects the leftovers into a list:
first, *rest = (1, 2, 3, 4)       # rest = [2, 3, 4]
*init, last = (1, 2, 3, 4)        # init = [1, 2, 3]
first, *mid, last = (1, 2, 3, 4)  # mid = [2, 3]




# Ignore values with _ (a convention, not a keyword):
name, _, city = ("Asha", 30, "Pune")





# Nested unpacking
(a, b), c = (1, 2), 3
print("a, b, c ==>>", a, b, c)

name, (lat, lon) = ("Pune", (18.5, 73.8))




# Unpacking in loops
for k, v in {"a": 1, "b": 2}.items():
    print(k, v)

for i, ch in enumerate("ab"):
    print(i, ch)

for a, b in zip([1, 2], ["x", "y"]):
    print(a, b)





# Unpacking into functions and other collections
def add(x, y): return x + y
args = (3, 4)
add(*args)                   # 7
merged = (*(1, 2), *[3, 4])  # (1, 2, 3, 4)






# 7. Returning several values
# A function that "returns multiple values" really returns one tuple:
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 1, 9])    # 1, 9
result = min_max([4, 1, 9])    # (1, 9)








# 8. Hidden features and gotchas
# Tuples as dictionary keys
grid = {(0, 0): "start", (1, 2): "wall"}
grid[(1, 2)]                   # 'wall'





# A tuple is hashable only if all its items are:
hash((1, 2))        # works
# hash((1, [2]))      # TypeError: unhashable type: 'list'




# The += trap with a list inside
t = (1, [2])
# t[1] += [3]         # TypeError, but the list still changed!
print(t)            # (1, [2, 3])




# No tuple comprehension. Parentheses create a generator instead:
tuple(x * x for x in range(4))    # (0, 1, 4, 9)




# Tuples are compared with ==, not by position in memory. Don't rely on is for tuples.
# Variable-length arguments are tuples:
def show(*args):
    print(type(args), args)

show(1, 2, 3)      # <class 'tuple'> (1, 2, 3)






# match works nicely with tuples (Python 3.10+):
match point:
    case (0, 0): print("origin")
    case (x, 0): print("on x-axis", x)




# Tuples vs lists

# 	                                Tuple                   	List
# Changeable	                    No          	            Yes
# Brackets	                        ()             	            []
# Methods	                        2           	            11
# Dict key / set member	            Yes (if items hashable)	    No
# Speed and memory	                Slightly better	            Slightly worse





# 9. Related classes
# collections.namedtuple: a tuple whose items also have names.


from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x, p[1]            # 3, 4
x, y = p             # unpacking still works
p._asdict()          # {'x': 3, 'y': 4}
p._replace(x=10)     # Point(x=10, y=4), a new tuple


# typing.NamedTuple: the same idea with type hints.
from typing import NamedTuple

class Employee(NamedTuple):
    name: str
    age: int = 0

e = Employee("Asha", 30)
print("e:Employee ==>>", e)
# dataclass(frozen=True) is another option for immutable records with more features.
# Subclassing: class MyTuple(tuple) creates your own tuple type.


# Practice
# - Given t = (5, 3, 8, 3, 1), print how many times 3 appears, 
#   its first index, and the tuple in reverse.
# - Swap a = 1 and b = 2 in one line, then unpack (1, 2, 3, 4, 5) into first, 
#   middle (a list) and last.
# - Write a function that takes a list of numbers and returns its smallest, 
#   largest and average as one tuple, then unpack the result.










# Sets in Python

# A set (set) is an unordered collection of unique items. 
# It's changeable (you can add and remove items), 
# but every item must be hashable (immutable).

s = {1, 2, 3}
s = {1, 2, 2, 3, 3}      # {1, 2, 3}  duplicates vanish





# Ways to create one
set([1, 2, 2])           # {1, 2}
set("hello")             # {'h', 'e', 'l', 'o'}  (order varies)
set(range(3))            # {0, 1, 2}
{x % 3 for x in range(10)}   # set comprehension: {0, 1, 2}


# An empty set must be set(). {} makes an empty dict:
type({})       # <class 'dict'>
type(set())    # <class 'set'>
# set is a built-in class, so type({1}) gives <class 'set'>.




# 1. Uniqueness and what a set can hold
# {[1, 2]}          # TypeError: unhashable type: 'list'
{(1, 2)}          # OK: a tuple is hashable
# {{1, 2}}          # TypeError: a set is not hashable
{frozenset({1})}  # OK
# - Items must be hashable: numbers, strings, tuples of hashables, frozenset, None, bool.
# - 1, 1.0 and True count as the same item: {1, 1.0, True} gives {1}.
# - There is no order, no indexing and no slicing: s[0] raises a TypeError.
# - The order you see when printing can differ between runs, especially for strings.




# Remove duplicates from a list
nums = [3, 1, 3, 2, 1]
list(set(nums))                  # duplicates gone, order NOT guaranteed
list(dict.fromkeys(nums))        # duplicates gone, order kept: [3, 1, 2]



# 2. Adding and removing
s = {1, 2}
s.add(3)            # {1, 2, 3}
s.add(3)            # nothing happens
s.update([4, 5])    # add many: {1, 2, 3, 4, 5}
s.remove(5)         # KeyError if missing
s.discard(99)       # no error if missing
s.pop()             # removes and returns an ARBITRARY item
s.clear()           # empty set







# 3. Set operations
# Examples use a = {1, 2, 3, 4} and b = {3, 4, 5}.

# Operation	                Operator	 Method	                    Result
# Union (all items)	        a | b        a.union(b)	                {1, 2, 3, 4, 5}
# Intersection (common)	    a & b	     a.intersection(b)	        {3, 4}
# Difference (in a, not b)	a - b        a.difference(b)	        {1, 2}
# Symmetric difference   	a ^ b	     a.symmetric_difference(b)	{1, 2, 5}
# (in one, not both)





# Operator vs method: operators need both sides to be sets, but methods accept any iterable:
# a | [9]             # TypeError
a.union([9])          # {1, 2, 3, 4, 9}
a.intersection("12")  # works with any iterable




# Several sets at once
a.union(b, c)
a.intersection(b, c)
a | b | c





# 4. Comparison and relationship checks

# Check         	    Operator	Method
# Subset	            a <= b  	a.issubset(b)
# Proper subset  	    a < b	
# Superset	            a >= b  	a.issuperset(b)
# Proper superset	    a > b	
# No common items		            a.isdisjoint(b)
# Same items	        a == b	



{1, 2} <= {1, 2, 3}        # True
{1, 2}.isdisjoint({3, 4})  # True
{1, 2} == {2, 1}           # True (order doesn't matter)







# 5. In-place versions
# The normal operations return a new set. These change the original:

# Method	                        Operator        	Meaning
# update	                        a |= b  	        Union in place
# intersection_update	            a &= b          	Keep only common items
# difference_update	                a -= b          	Remove items found in b
# symmetric_difference_update	    a ^= b            	Keep items in only one



a = {1, 2, 3}
a -= {2}        # {1, 3}




# 6. All set methods at a glance
# Method	                                                                Returns
# add(x), update(*its)                      	                            None
# remove(x), discard(x), clear()	                                        None
# pop()	                                                                    an arbitrary item
# copy()	                                                                shallow copy
# union, intersection, difference, symmetric_difference     	            new set
# intersection_update, difference_update, symmetric_difference_update 	    None
# issubset, issuperset, isdisjoint	                                        True or False





# 7. Built-in functions and loops
len(s)
min(s)
max(s)
sum(s)
sorted(s)         # returns a LIST, sorted
3 in s            # very fast membership check
any(s)
all(s)
for item in s:    # order is not guaranteed
    print(item)







# 8. Real-world uses

# Remove duplicates
unique = set(items)

# Fast membership test (much faster than a list on big data)
banned = {"spam", "scam"}
if word in banned: ...

# Common items between two lists
set(list1) & set(list2)

# Items in one list but not the other
set(list1) - set(list2)

# Find duplicates in a list
seen, dupes = set(), set()
for x in items:
    if x in seen:
        dupes.add(x)
    seen.add(x)

# Compare two lists ignoring order and repeats
set(a) == set(b)








# 9. Hidden features and gotchas
# Speed: in, add and remove take constant time on average, 
# compared with linear time for lists.

# Don't change a set while looping over it. This raises RuntimeError:

for x in s:
    s.remove(x)        # error
for x in list(s):      # loop over a copy
    s.remove(x)

# pop() is arbitrary, not "the first" or "the last".







# Sets of sets need frozenset:
groups = {frozenset({1, 2}), frozenset({3})}


# Dictionary views behave like sets:
{"a": 1, "b": 2}.keys() & {"a", "z"}    # {'a'}
# Copying is shallow. b = a makes two names for one set; use b = a.copy() or set(a).




# Unpacking and combining
{*a, *b}               # same as a | b
first, *rest = {1, 2}  # works, but order is arbitrary





# 10. Related classes
# frozenset: an immutable set. It has all the read-only methods 
# (union, intersection, issubset, and so on) but no add or remove. 
# It's hashable, so it can be a dictionary key or a member of another set.

f = frozenset([1, 2, 3])
# f.add(4)                 # AttributeError
{f: "value"}             # OK as a dict key


# Others
# collections.abc.Set and MutableSet: base classes for building your own set-like types.
# collections.Counter: acts like a "multiset" that counts duplicates and supports +, -, &, |.
# class MySet(set): subclass set to extend it.







# Sets vs lists vs tuples vs dicts
# 	                        List    	Tuple   	Set     	Dict
# Ordered	                Yes     	Yes     	No      	Yes (by insertion)
# Changeable	            Yes        	No      	Yes     	Yes
# Duplicates	            Yes     	Yes     	No      	Keys: No
# Indexing	                Yes     	Yes        	No      	By key







# Practice
# - Given a = [1, 2, 3, 4, 4] and b = [3, 4, 5, 6], print the common items, 
#   the items only in a, and all unique items from both.
# - Write a function that returns True if a list has any duplicate 
#   (hint: compare len(list) with len(set(list))).
# - Given "python" and "typhoon", print the letters they share and the letters 
#   that appear in only one of them.