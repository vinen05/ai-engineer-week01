import numpy as np

print("\nCreate a one-dimensional NumPy array.")
array = np.array([1, 2, 3])
print("One Dimension Array Value's: ", array)

print("\nPerform one-dimensional NumPy array addition, subtractions and multiplication.")
print("One Dimension Array Addition Value's: ", array + 1)
print("One Dimension Array Subtraction Value's: ", array - 1)
print("One Dimension Array Multiplication Value's: ", array * 1)
print("One Dimension Array Division Value's: ", array / 1)
print("One Dimension Array Power of 5 Value's: ", array ** 5)

print("\nPerform one-dimensional NumPy array Vectorized math funcs.")
print("One Dimension Array Square Root Value's: ", np.sqrt(array))
print("One Dimension Array Rounding Value's: ", np.ceil(np.sqrt(array)))
print("One Dimension Array Round Down Value's: ", np.floor(np.sqrt(array)))
print("One Dimension Array Rounding Up Value's: ", np.ceil(np.sqrt(array)))

print("\nPerform Area of a Circle using one-dimensional NumPy array Vectorized math funcs.")
print("One Dimension Array Area of a Circle Value's: ", np.pi * array ** 2)

print("\nCreate a two-dimensional NumPy array.")
array2D = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\nTwo Dimension Array Value's: ", array2D)

print("\nPerform two-dimensional NumPy array addition, subtractions and multiplication.")
print("\nAddition")
addition = array2D[0,2] + array2D[1,2]
print(f"Addition of Two Array Value's: {array2D[0,2]} + {array2D[1,2]} = {addition}")

print("\nSubtraction")
subtraction = array2D[2,1] - array2D[0,2]
print(f"Subtraction of Two Array Value's: {array2D[2,1]} - {array2D[0,2]} = {subtraction}")

print("\nMultiplication")
multiplication = array2D[2,1] * array2D[0,2]
print(f"Multiplication of Two Array Value's: {array2D[2,1]} * {array2D[0,2]} = {multiplication}")

array2 = np.array([4, 5, 6])
print("\nPerform one and two dimensional NumPy array addition, subtractions and multiplication.")
print(f"Addition of Two Array Value's: {array} + {array2} = {array + array2}")
print(f"Subtraction of Two Array Value's: {array} - {array2} = {array - array2}")
print(f"Multiplication of Two Array Value's: {array} * {array2} = {array * array2}")
print(f"Division of Two Array Value's: {array} / {array2} = {array / array2}")
print(f"Power of Two Array Value's: {array} ** {array2} = {array ** array2}")

print("\nCalculate mean, median, maximum and minimum.")
sales = np.array([1200, 1500, 1800, 900, 2100])

print(f"\nSale of One Array Value's: {sales}")

print("Total Sum of all Value's:", np.sum(sales))
print("Average:", np.mean(sales))
print("Maximum:", np.max(sales))
print("Minimum:", np.min(sales))

print("\nPractice slicing and filtering.")
array2D = np.array([[1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12],
                    [13, 14, 15, 16]])

print("\nVertical is column and Horizontal is row")
print(f"\nTwo Dimension Array Value's: {array2D}")
print(f"\nGet first Two Column and 2 Rows : \n{array2D[0:2, 0:]}")
print(f"\nGet last Two Column and 2 Rows : \n{array2D[2:,2:]}")
print(f"\nGet Second Column : \n{array2D[0:,2:3]}")

print("\nGenerate random numbers and calculate their statistics.")
numbers = np.random.randint(1, 101, size=10)
print("Random Numbers:", numbers)

print("\nStatistical Analysis")
print("--------------------")

print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Standard Deviation:", np.round(np.std(numbers)))
print("Variance:", np.var(numbers))
print("Minimum:", np.min(numbers))
print("Maximum:", np.max(numbers))
print("Sum:", np.sum(numbers))

print("\nGenerate 50 random integers between 1 and 500.Calculate their mean and median.\nFind the largest and smallest numbers.\nCalculate standard deviation and variance.\nCount how many numbers are greater than 250.")

numbers = np.random.randint(1, 501, size=50)
print("\nRandom Numbers:", numbers)

print("\nStatistical Analysis")
print("--------------------")

print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Smallest:", np.min(numbers))
print("Largest:", np.max(numbers))
print("Standard Deviation:", np.round(np.std(numbers)))
print("Variance:", np.round(np.var(numbers)))
print("Greater then 250:", np.sum(numbers > 250))