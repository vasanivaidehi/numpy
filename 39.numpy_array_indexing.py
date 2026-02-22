import numpy as np

arr=np.array([1,2,3,4])
arr1=np.array([[1,2,3],[4,5,6]])
arr2=np.array([[[1,2,3],[4,5,6]],[[9,8,7],[6,5,4]]])

print("one dimensional array",arr[0])
print("addtion of index",arr[1]+arr[2])
print("two dimensional array",arr1[0,2])
print("3 dimensional array",arr2[1,0,1])
print("negative indexing",arr2[1,0,-1])