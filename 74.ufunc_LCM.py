import numpy as np

num1=5
num2=8
arr1=([2,3,9])

arr=np.lcm(num1,num2)
newarr=np.lcm.reduce(arr1)

print(arr)
print(newarr)