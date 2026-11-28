# Array operation : Numpy allows us to perform element wise operations on arrays.
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])

print(a)
print(b)

# Arithmetic Operations :
c=a+b
print("Addition ",c)

c=a-b
print("Subtraction ",c)
print(c)

c=a*b
print("Multiplication ",c)

c=a/b
print("Division ",c)

# floor division 
c=a//b
print("Floor Division ",c)

# Modulo 
c=a%b
print("Modulo ",c)

# power a
c=a**2
print(c)
# power b
c=b**2
print(c)

# Comparison : Equal,Not equal,Greater,Lesser,Greater equal,Less equal
a=np.array([1,2,3])
b=np.array([1,2,3])
c=np.array([4,5,6])

print(a==b)
print(a==c)

print("A is greater than B ?  --> ", a > b)
print("A is equal to B ? --> ",a==b)
print("A is greater than C ?  --> ", a > c)

print("B is smaller than C ? --> ",b < c)

# Unary Operations :
a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])

print(-a)
print(+b)

print(np.abs(-a))
print(np.abs(a))

print(np.sqrt(a))


# Mixed Operations : 
c=a*2+b-1*1
print(c)


