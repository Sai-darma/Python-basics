# #importing an array
# import array as arr

# numbers = arr.array("i",[1,2,3,4,5])
# print(type(numbers))

# #adding an element in array 
# numbers = [1,2,3,4,5]
# numbers[0]=10
# print(numbers)

# #.append():
# numbers.append(7)
# print(numbers)

# #.inserts():
# numbers.insert(2,6)
# print(numbers)

# #extend():
# numbers.extend([8,9])
# print(numbers)
import array as arr
import numpy as np

A1D = np.array([1,2,3,4,5])
print(A1D)

# 2D array
A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D)
#methods and operation in numpy array
A1D = np.array([1,2,3,4,5])
print(A1D.size)

#returns the total numbers of elements
A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D.ndim)

A1D = np.array([1,2,3,4,5])
print(A1D.size)

A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D.shape)
#dtype returns the datatype of the element

A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D.dtype)

A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D.ndim)
