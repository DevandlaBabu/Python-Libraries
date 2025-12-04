import numpy as np
array=np.array("A")
print(array.ndim)

array=np.array([1,2,3,4,5])
print(array.ndim)

array=np.array([[["a","c","k"],["A","H","g"],['s','x','u']],
                [["q","w","e"],["S","T","U"],['d','f','v']]
                ,[['b','l','o'],["Y","D","F"],["J","M","L"]]])
print(array.ndim)
print(array[0][0][0])
word=array[2,0,0]+array[0,0,0]+array[2,0,0]+array[0,2,2]
print(word)