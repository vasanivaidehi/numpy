import numpy as np

arr1=np.array([1,2,3,4])
arr2=np.array([5,6,7,8])

a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])

arr=np.concatenate((arr1,arr2))
newarr=np.concatenate((a,b),axis=1)
newarr1=np.stack((arr1,arr2),axis=1)
newarr2=np.hstack((arr1,arr2))
newarr3=np.vstack((arr1,arr2))
newarr4=np.dstack((arr1,arr2))

print("join two arrays",arr)
print("2-d array",newarr)
print("joing arrayb using stack",newarr1)
print("joing arrayb using hstack",newarr2)
print("joing arrayb using vstack",newarr3)
print("joing arrayb using dstack",newarr4)