import numpy as np

arr=np.array([1,3,1,5,8,2,2,6,1,5,2,5,2])
arr1=np.array([1,2,3,4,5])
arr2=np.array([3,4,5,6,7])

newarr=np.unique(arr)
newarr1=np.union1d(arr1,arr2)
newarr2=np.intersect1d(arr1,arr2)
newarr3=np.setdiff1d(arr1,arr2)
newarr4=np.setxor1d(arr1,arr2)

print(newarr)
print(newarr1)
print(newarr2)
print(newarr3)
print(newarr4)
