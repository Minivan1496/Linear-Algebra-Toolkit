
from helpers import(pause)
from Matrices import(matrix_addition, matrix_subtraction, matrix_multiplication)
from vectors import(vector_subtraction,vector_addition,vector_dot_product,vector_cross_product,scalar_multiplication)

def matrix_operations():
    while True:
        print("1 = Addition")
        print("2 = Subtraction")
        print("3 = Multiplication")
        print("4 = Back to main menu")

        try:
            operation = int(input("Enter Operation: "))
        except ValueError:
            print("Invalid Operation")
            continue

        if operation == 1:
            matrix_addition()
        elif operation == 2:
            matrix_subtraction()
        elif operation == 3:
            matrix_multiplication()
        elif operation == 4:
            break
    pause()

def vector_operations():
    while True:
        print("1 = Addition")
        print("2 = Subtraction")
        print("3 = Cross Product")
        print("4 = Dot Product")
        print("5 = Scalar Multiplication")
        print("6 = Back to main menu")

        try:
            operation = int(input("Enter Operation: "))
        except ValueError:
            print("Invalid Operation")
            continue

        if operation == 1:
            vector_addition()
        elif operation == 2:
            vector_subtraction()
        elif operation == 3:
            vector_cross_product()
        elif operation == 4:
            vector_dot_product()
        elif operation == 5:
            scalar_multiplication()
        elif operation == 6:
            break


    pause()










