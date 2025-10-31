#Practical:1 Create and tranform vectors and matrices (the transpose vector (matrix) conjugate)
#transposeof a vector (matrix)

#Program to transpose a matrix
#using numpy

#Taking Input of Matrix From user (User Define matrix Input)
#NR: Number of Rows
#NC: Number of Column
import numpy as np
NR  = int(input("Enter the number of rows:"))
NC  = int(input("Enter the number of columns:"))

print("Enter the entires in a Single line (separated by space): ")
 #User input of entries in a
 # Single line separated by space
entries = list(map(int, input().split()))

# For printing the matrix 
matrix = np.array(entries).reshape(NR,NC)
print("Matrix X is as follows:",'/n', matrix) 

#For transposing the matrix
print("Transpose of matrix X is as follows:",'/n',np.transpose(matrix))
