# main.py

# from . import calculator
# from module_1 import calculator
import module_1.calculator as calculator


def runCalculator():
    print(calculator.x)
    print(calculator.add(10, 20))

# runCalculator()