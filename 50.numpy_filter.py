import numpy as np

arr=np.array([41,42,43,44])

filter_arr = arr%2==0
filter_arr1=arr>42

newarr=arr[filter_arr]
newarr1=arr[filter_arr1]

print(newarr)
print(newarr1)