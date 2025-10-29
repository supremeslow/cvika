import numpy as np

#a = np.array([1, 2, 3, 4])
#print(a*2)

#matrix = np.array([[1,2], [3,4]])
#print(matrix)
#print(matrix.shape)

#a = np.array([1, 2, 3])
#b= np.array([10, 20, 30])

#print(a+b)
#print(a*b)
#print(a**2)
#print(a * 10)

A = np.array([[1,2],
              [3,4]])
B = np.array([[5,6],
              [7,8]])
#print(A+B)
#print(A @ B)

print(A.T)
print(np.linalg.det(A))
print(np.linalg.inv(A))
