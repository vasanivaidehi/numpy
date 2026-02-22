import numpy as np

arr=np.array([1,2,3,4,5,6,7,8])
arr1=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
arr2=np.array([[1,2,3],[4,5,6]])

newarr=arr.reshape(2,4)
newarr1=arr1.reshape(2,3,2)
newarr2=arr2.reshape(-1)

print("reshape to 1-d array to 2-d array",newarr)
print("reshape to 1-d array to 3-d array",newarr1)
print("flatting array: converting multidimensional array to 1-d array",newarr2)