# import this
# from re import match
from module_1.main import runCalculator
# import module_1.main
# import module_1.main as module1Calculator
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
    x = x + add.x
    y = y + add.y
    return lambda a : a + x + y

add.x = 5.4
add.y = 3.4
add.name = "hardik"

# print("add = = >>", add(10, 20)(50))
# print("type = =>", type(add))
# print("add.x = = >>", add.x)
# print("add.y = = >>", add.y)
# print("add.name = = >>", add.name)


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

PI: Final[float] = 3.14159
print("PI = = >", PI)
PI = 5.55
print("PI = = >", PI)