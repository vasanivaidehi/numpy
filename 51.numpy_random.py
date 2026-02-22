from numpy import random

x=random.randint(100,size=(5))
x1=random.rand(6)
x2=random.randint(100,size=(3,5))
x3=random.rand(3,5)
x4=random.choice([1,5,2,8,9])
x5=random.choice([1,5,2,8,9],size=(2,3))

print(x)
print(x1)
print(x2)
print(x3)
print(x4)
print(x5)