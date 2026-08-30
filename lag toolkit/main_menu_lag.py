from sympy.matrices.common import MatrixOperations
from lag_operations import(matrix_operations, vector_operations)
from Matrices import(inverse, determinant, rank_nullity, diagonalisation, eigen)


while True:
    print("\n**LinearAlgebra Toolkit**")
    print("1 = matrix operations")
    print("2 = vector operations")
    print("3 = determinant")
    print("4 = inverse")
    print("5 = eigenvalues and eigenvectors")
    print("6 = diagonalisation")
    print("7 = rank and nullity")
    print("8 = Exit")

    try:
        user_input = int(input("Enter your option:"))
    except ValueError:
        print("**INVALID INPUT**")
        continue

    if user_input == 1:
        matrix_operations()
    elif user_input == 2:
        vector_operations()
    elif user_input == 3:
        determinant()
    elif user_input == 4:
        inverse()
    elif user_input == 5:
        eigen()
    elif user_input == 6:
        diagonalisation()
    elif user_input == 7:
        rank_nullity()
    elif user_input == 8:
        print("GoodBye!")
        break





