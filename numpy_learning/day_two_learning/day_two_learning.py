import numpy as np

print("\nCreate a BroadCasting using NumPy array.")
array = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
array2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])

print("Array Shape: ", array.shape)
print("Array2 Shape: ", array2.shape)

print("Array is broadcast to: ", array * array2)

print("\nPerform a Reshaping, Manipulation & Array Modification Methods")
print("\nInsert a new value in Numpy One Dimensional Array")

print(f"One Dimensional Array before inserted a value:{array}")
print(f"One Dimensional Array after inserted a value {100} and New One Dimensional Array is: {np.insert(array,2,100)}")

print("\nInsert a new value in Numpy Two Dimensional Array")

arr2D = np.array([[1,2],[3, 4]])

print(f"Two Dimensional Array before inserted a value:{arr2D}")
print(f"Two Dimensional Array after inserted a value {[5,6]} and New Two Dimensional Array is: {np.insert(arr2D,2,[5,6],axis=0)}")

print("\nConcatenating Two Different Numpy One Dimensional Array's into a Single One Dimensional Array")

array1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
array2 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print(f"Two Different Array before Concatenating: Array1 : {array1} & Array2 : {array2}")
print(f"Two Different Array after Concatenating: {(np.concatenate((array,array2)))}")

print("\nDeleting a value from a Numpy One Dimensional Array's")

print(f"One Dimensional Array before deleting a value:{array}")
print(f"One Dimensional Array after deleting a value:{np.delete(array,2)}")

print(f"Two Dimensional Array before deleting a value:{arr2D}")
print(f"Two Dimensional Array after deleting a value:{np.delete(arr2D,1,axis=0)}")