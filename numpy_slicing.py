import numpy as np
array=np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
print(array.ndim)

#array[start:end:step]===slicing
#print(array[::-2])
print(array[:,0:3])

#print(array[0],array[1],array[2])