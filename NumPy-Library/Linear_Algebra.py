# Linear Algebra : Machine learning uses vectors,matrices and mathematical operation extensively.

import numpy as np

# Matric Multiplication : 
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])

result=np.dot(a,b)
# Matrix multiplication 
print(result)
print(a@b)

# Element wise multiplication
print(a*b)

# Transpose : Converts rows into columns and columns into rows.
arr=np.array([[1,2,3],
              [4,5,6]])

print(arr.T)

# Determinant : 
arr=np.array([[1,2],[3,4]])
print(np.linalg.det(arr))

# Inverse of matrix : Calculates the inverse if the matrix is invertible
print(np.linalg.inv(arr))

# Solving linear equations :
# 2x + y = 5
# x + 3y = 6

# Use Numpy : 
A=np.array([[2,3],[4,5]])
B=np.array([6,7])
solution= np.linalg.solve(A,B)
print(solution)


# View vs Copies :
# view : A view shares the original array's indexing data
arr=np.array([10,20,30,40,50])
new_arr=arr.view()
new_arr[0]=100
new_arr[1]=200
print(arr)
print(new_arr)

# Basic slicing returns a view , while advanced indexing generally return a copy.

# copy : A copy creates independent data.
new_arr=np.array(arr)
print(arr)
# The original remains unchanged.

# Handling missing and invalid values : Real world dataset are not always clean.
arr=np.array([10,20,30,np.nan,40,50])

# np.nan represent a missing numerical value.
print(np.isnan(arr))