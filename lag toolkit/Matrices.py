import numpy as np
from helpers import(matrix_input, pause)


def inverse():
    matrix = matrix_input()

    if matrix.shape[0] != matrix.shape[1]:
        print("A does not have an inverse because it is not a square matrix.")
        pause()
        return

    det_matrix = np.linalg.det(matrix)

    if np.isclose(det_matrix, 0):
        print("A does not have an inverse because det(A) = 0.")
    else:
        inverse_matrix = np.linalg.inv(matrix)

        print("Inverse:")
        print(inverse_matrix)

    pause()

def determinant():
    matrix = matrix_input()

    if matrix.shape[0] != matrix.shape[1]:
        print("A does not have an inverse because it is not a square matrix.")
        pause()
        return

    det_matrix = np.linalg.det(matrix)

    print(f"Determinant: {det_matrix}")

    pause()

def matrix_addition():
    try:
        n = int(input("Enter the number of matrices: "))

        if n < 2:
            print("You need at least 2 matrices.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = matrix_input()

    for i in range(n - 1):
        matrix = matrix_input()

        if matrix.shape != result.shape:
            print("Matrices must have the same dimensions.")
            return

        result = result + matrix

    print("Result:")
    print(result)

    pause()

def matrix_subtraction():
    try:
        n = int(input("Enter the number of matrices: "))

        if n < 2:
            print("You need at least 2 matrices.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = matrix_input()

    for i in range(n - 1):
        matrix = matrix_input()

        if matrix.shape != result.shape:
            print("Matrices must have the same dimensions.")
            return

        result = result - matrix

    print("Result:")
    print(result)

    pause()

def matrix_multiplication():
    try:
        n = int(input("Enter the number of matrices: "))

        if n < 2:
            print("You need at least 2 matrices.")
            return

    except ValueError:
        print("**INVALID INPUT**")
        return

    result = matrix_input()

    for i in range(n - 1):
        matrix = matrix_input()

        if matrix.shape != result.shape:
            print("Matrices must have the same dimensions.")
            return

        result = result * matrix

    print("Result:")
    print(result)

    pause()

def rank_nullity():

    matrix = matrix_input()

    dimension = matrix.ndim

    rank = np.linalg.matrix_rank(matrix)

    nullity = rank - dimension

    print(f"Rank: {rank}")
    print(f"Nullity: {nullity}")

    pause()

def diagonalisation():

    matrix = matrix_input()

    diagonal = matrix.diagonal()

    print("diagonalisation:")
    print(diagonal)

    pause()


def eigen():
    matrix = matrix_input()

    if matrix.shape[0] != matrix.shape[1]:
        print("**ERROR:** Matrix must be square.")
        pause()
        return

    eigenvalues, eigenvectors = np.linalg.eig(matrix)

    print("\nEigenvalues and corresponding eigenvectors:\n")

    for i in range(len(eigenvalues)):
        print(f"λ = {eigenvalues[i]}")
        print(f"v = {eigenvectors[:, i]}")
        print()

    pause()




