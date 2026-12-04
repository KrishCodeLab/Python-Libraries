# Mathematical functions : Numpy provides a wide range of mathematical functions that work element wise on arrays.

import numpy as np
x=np.array([1,2,3,4])
y=np.array([1,2,3,4])

# Arithmetic : add,subtract,multiply,negative,divide,floor_divide,true_divide

# add :
print(np.add(x,y))

# subtract :
print(np.subtract(x,y))

# multiply :
print(np.multiply(x,y))

# divide :
print(np.divide(x,y))

# floor divide :
print(np.floor_divide(x,y))

# true_divide : 
print(np.true_divide(x,y))


# Remainder : mod,remainder,power,sqrt,cbrt

# mod :
print(np.mod(x,y))

# remainder :
print(np.remainder(x,y))




# power / Roots : abs,sign,power,sqrt

# power :
print(np.power(x,y))

# abs :
print(np.abs(x-1.5))

# sign
print(np.sign(x-1.5))

# sqrt
print(np.sqrt(x))