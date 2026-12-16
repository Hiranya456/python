import numpy as np
arr = np.array([[10, 20, 30],
                [40, 50, 60]])
print("First element:", arr[0, 0])
print("Addition",arr + 10)
print("Multiplication",arr * 2)
print("Transpose",arr.T)
print("\nSum of all elements:", np.sum(arr))
print("Maximum element:", np.max(arr))
print("Minimum element:", np.min(arr))
