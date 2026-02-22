import numpy as np

arr=np.array([1,2,3,4,5,6,7,8,9])
arr1=np.array([[1,2,3,4,5],[7,8,9,6,5]])

print("slicing the array",arr[1:6])
print("we define only start condition in the array",arr[3:])
print("we define only end condition in the array",arr[:3])
print("negative slicing",arr[-3:-1])
print("steps of slicing array",arr[1:7:2])
print("2-D array slicing",arr1[1,1:3])
print("return 1 element from both index",arr1[0:2,2])
print("from both index slice the element",arr1[0:2,1:4])