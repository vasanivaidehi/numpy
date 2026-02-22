import numpy as np

arr=np.array([1,2,3,4,5,4,7,4])

x=np.where(arr==4)
x1=np.searchsorted(arr,2)

print(x)
print(x1)

