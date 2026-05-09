import numpy as np

# Create Matrices
matrix1 = np.array([
    [1, 2],
    [3, 4]
])

matrix2 = np.array([
    [5, 6],
    [7, 8]
])

# Print Matrices
print("Matrix 1:")
print(matrix1)

print("\nMatrix 2:")
print(matrix2)

# Matrix Addition
addition = matrix1 + matrix2

print("\nAddition:")
print(addition)

# Matrix Subtraction
subtraction = matrix1 - matrix2

print("\nSubtraction:")
print(subtraction)

# Matrix Multiplication
multiplication = np.dot(matrix1, matrix2)

print("\nMultiplication:")
print(multiplication)

# Matrix Transpose
transpose = matrix1.T

print("\nTranspose:")
print(transpose)

# Determinant
determinant = np.linalg.det(matrix1)

print("\nDeterminant:")
print(determinant)

# Inverse Matrix
inverse = np.linalg.inv(matrix1)

print("\nInverse:")
print(inverse)

