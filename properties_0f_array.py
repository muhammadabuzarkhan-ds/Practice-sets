import numpy as np

array_prop = np.array ([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15.5]])
print(array_prop)
print("Shape of the array is : ",array_prop.shape)
print("Size of the array is : ",array_prop.size)
print("Number of dimensions of the array is : ",array_prop.ndim)
print("Data type of the array is : ",array_prop.dtype)

#Chage the type of the array
covertedtype = array_prop.astype('int')
print(covertedtype.dtype)




