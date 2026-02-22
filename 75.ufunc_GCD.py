import numpy as np

num1=4
num2=8
arr=np.array([20,15,40,25])

x=np.gcd(num1,num2)
newarr=np.gcd.reduce(arr)

print(x)
print(newarr)