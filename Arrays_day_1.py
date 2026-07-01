#Chapter 01 : Introduction to Python Numpy Arrays Creation
list =[1, 2, 3, 4, 5]
print(list)

#Day 1: Arrays in Python Numpy
import numpy as np
pyp_array = np.array([1, 2, 3, 4, 5])
print(pyp_array)
print(type(list))
print(type(pyp_array))

#2d Array
list2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(list2d)

#2d array using numpy
pyp_twodarray = np.array([[4,6,9],[1,5,9],[4,6,9]])
print(pyp_twodarray)

#zero filled array using numpy
pyp_zerofilled = np.zeros((2,5))
print(pyp_zerofilled)

#1 filled array using numpy
pyoenefilled = np.ones((3,4))
print(pyoenefilled)

#array filled with any value using numpy
pypmychoice = np.full((5,10),34)
print(pypmychoice)

#Day 2: 
#Sequence of numbers using numpy1 
pyp_sequece = np.arange(1,20,3)
print(pyp_sequece)

#identity matrixx usig numpy
pyp_identity = np.eye(4)
print(pyp_identity)




