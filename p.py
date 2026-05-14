import numpy as np
a=np.array([4,5,6,7,8])
print(a)
for i in a:
    print(i+2)


b=np.array([[4,5,6],[7,8,9],[9,8,7]])
for j in b:
    for k in j:
        print(k)

list1=[5,6,7]
list2=[7,6,4]
print(list1+list2)

c=np.array([5,6,3])
d=np.array([5,7,3])
print(c+d)


c=np.array([5,6,3])
d=np.array([5,7,3])
arr=np.concatenate((c,d))
print(arr)



   



