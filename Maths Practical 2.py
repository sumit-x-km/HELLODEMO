#Practical 2: Generate the matrix into echelon form and find its rank.
#using numpy

#Taking Input of Matrix From User (User Define matrix Input)
#NR: Number of Rows 
#NC: Number of column
import numpy as np

NR = int(input("Enter the number of rows:"))
NC = int(input("Enter the number of columns:"))

print("Enter the entires in a single line (separated by space): ")
# User input of entries in a 
# Single line separated by space
entries = list(map(int, input().split()))

#For printing the matrix 
matrix = np.array(entries).reshape(NR,NC)
print("Matrix X is as follows:",'/n', matrix)

#For finding the Rank of a Matrix
print ("The Rank of a Matrix is:",np.linalg.matrix_rank(matrix))

