# Broadcasting : Broadcasting allows numpy to perform operations an array of different shapes efficiently.
import numpy as np
a=[[1,2,3],
   [4,5,6],
   [7,8,9]]

b=np.array([100,200,300])
# b broadcasted
c=a+b 
print(c)

# How broadcasting works ? 
# Numpy compass shpaes from the rightmost dimension.
# Dimension are compatible when they are equal or one of them is 1.If one array has fewer dimensions numpy adds leading 1 to its shape.
# The smaller array is duplicated (Virtically not in memory ) to match the larger array.


