from helpers import(vector_input, pause)
import numpy as np

def vector_addition():
    try:
        n = int(input("Enter the number of vectors: "))

        if n < 2:
            print("You need at least 2 vectors.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = vector_input()

    for i in range(n - 1):
        vector = vector_input()
        if vector.shape != result.shape:
            print("Vectors must have the same dimensions.")
            return

        result = result + vector

    print("Result:")
    print(result)

    pause()

def vector_subtraction():
    try:
        n = int(input("Enter the number of vectors: "))

        if n < 2:
            print("You need at least 2 vectors.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = vector_input()

    for i in range(n - 1):
        vector = vector_input()
        if vector.shape != result.shape:
            print("Vectors must have the same dimensions.")
            return

        result = result - vector

    print("Result:")
    print(result)

    pause()

def vector_dot_product():
    try:
        n = int(input("Enter the number of vectors: "))

        if n < 2:
            print("You need at least 2 vectors.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = vector_input()

    for i in range(n - 1):
        vector = vector_input()
        if vector.shape != result.shape:
            print("Vectors must have the same dimensions.")
            return

        result = np.dot(vector, result)

    print(f"Dot product: {result}")

    pause()

def vector_cross_product():
    try:
        n = int(input("Enter the number of vectors: "))

        if n < 2:
            print("You need at least 2 vectors.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = vector_input()

    for i in range(n - 1):
        vector = vector_input()
        if vector.shape != result.shape:
            print("Vectors must have the same dimensions.")
            return

        result = np.cross(vector, result)

    print("Result:")
    print(result)

    pause()

def scalar_multiplication():

    vector = vector_input()

    try:
        x = float(input("Enter value of scalar:"))
    except ValueError:
        print("**INVALID INPUT**")

    result = vector * x
    print("Result:")
    print(result)

    pause()



