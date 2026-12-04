# Broadcasting : Broadcasting allows numpy to perform operations an array of different shapes efficiently.
import numpy as np
a=[[1,2,3],
   [4,5,6],
   [7,8,9]]

b=np.array([100,200,300])
# b broadcasted
c=a+b 
# print(c)

# How broadcasting works ? 
# Numpy compass shpaes from the rightmost dimension.
# Dimension are compatible when they are equal or one of them is 1.If one array has fewer dimensions numpy adds leading 1 to its shape.
# The smaller array is duplicated (Virtically not in memory ) to match the larger array.


# Aggregation functions : It summarizes data from array by returning a single value.

# np.sum :
print(a)
print(np.sum(a))

print("Sum of 2D array using axis = 0 for column and axis = 1 for row : ")
# axis 0 to travers by column
print(np.sum(a,axis=0))

# axis 1 to travers by row
print(np.sum(a,axis=1))


# np.prod
print(np.prod(a))

product=1
for i in range(1,10):
  product *=i
print(product)

print("Product of 2D array using axis = 0 for column and axis = 1 for row : ")
# Printing product column wise
print(np.prod(a,axis=0))

# Printing product row wise
print(np.prod(a,axis=1))


# np.mean() : Average
print(np.mean(a))

print("Average of 2D array using axis = 0 for column and axis = 1 for row : ")

# printing average column wise
print(np.mean(a,axis=0))

# printing average row wise
print(np.mean(a,axis=1))

# np.min() : Minimum 
print(np.min(a))

print("Minimum of 2D array using axis = 0 for column and axis = 1 for row : ")

# printing minimum column wise
print(np.min(a,axis=0))
# printing minimum row wise
print(np.min(a,axis=1))

# np.max() : Maximum 
print(np.max(a))

print("Maximum of 2D array using axis = 0 for column and axis = 1 for row : ")
# printing maximum column wise
print(np.max(a,axis=0))
# printing maximum row wise
print(np.max(a,axis=1))


# Printing same index when argmin and argmax appliead on sorted 2D array

# np.argmin() : Prints index of min
print(np.argmin(a))
print(np.argmin(a,axis=0))
print(np.argmin(a,axis=1))

# np.argmax() : Prints index of max
print(np.argmax(a))
print(np.argmax(a,axis=0))
print(np.argmax(a,axis=1))


# np.std() : Standard deviation 
print(np.std(a))

print(np.std(a,axis=0))
print(np.std(a,axis=1))


# np.var() : Variance 
print(np.var(a))

print(np.var(a,axis=0))
print(np.var(a,axis=1))
