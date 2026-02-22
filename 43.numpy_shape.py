import numpy as np

arr=np.array([1,2,3,4,5])
arr1=np.array([[1,2,3],[3,4,5]])
arr2=np.array([[[1,2,3,4],[5,6,7,8]],[[1,2,3,4],[5,6,7,8]]])
arr3=np.array([1,2,3,4],ndmin=5)

print("1-d array",arr.shape)
print("2-d array",arr1.shape)
print("3-d array",arr2.shape)
print(arr)
print("dimensional array:",arr3.shape)