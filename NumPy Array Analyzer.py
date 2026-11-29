
import numpy as np


n = int(input("Enter a digit: "))


numbers = list(map(int, input("Enter Numbers: ").split()))
arr = np.array(numbers)


print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))


print("Sliced array:", arr[1::2])


result = arr + 5
print("Array after adding 5:", result)


print("Mean (2 decimal places): {:.2f}".format(np.mean(result)))
