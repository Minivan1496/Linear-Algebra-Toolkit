import numpy as np

def matrix_input():

    while True:
        try:
            r = int(input("Number of rows: "))
            c = int(input("Number of columns: "))

            if r <= 0 or c <= 0:
                raise ValueError

            vals = list(map(float, input(
                f"Enter {r*c} numbers separated by spaces: "
            ).split()))

            if len(vals) != r * c:
                raise ValueError

            break

        except ValueError:
            print("**INVALID INPUT**")

    mat = np.array(vals).reshape(r, c)

    print("\nMatrix:")
    print(mat)

    return mat

def pause():
    input("\nPress Enter to return to the menu...")



def vector_input():
    while True:
        try:
            values = list(map(float, input("Enter vector values separated by spaces: ").split()))

            if len(values) == 0:
                raise ValueError

            return np.array(values)

        except ValueError:
            print("**INVALID INPUT**")
