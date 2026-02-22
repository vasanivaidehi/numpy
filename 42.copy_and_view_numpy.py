import numpy as np

arr=np.array([1,2,3,4,5])
x=arr.copy()
y=arr.view()
y[0]=32
x[0]=89
arr[0]=76

print(arr)
print(x)
print(y)
print(x.base)
print(y.base)