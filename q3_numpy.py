"""
DTS 216 - Python for Data Science
Question 3: NumPy Practice
"""
import numpy as np

np.random.seed(42)  # fixes the random numbers so results are reproducible

print("=" * 50)
print("3. NUMPY PRACTICE")
print("=" * 50)

# Create a 5x5 array of random integers between 1 and 100
arr = np.random.randint(1, 101, size=(5, 5))
print("Original 5x5 array:\n", arr)

# --- Indexing and slicing ---
print("\nElement at row 0, col 0:", arr[0, 0])
print("First row:", arr[0, :])
print("First column:", arr[:, 0])
print("Sub-array (rows 0-1, cols 0-1):\n", arr[0:2, 0:2])

# --- Boolean indexing: values greater than 50 ---
mask = arr > 50
print("\nBoolean mask (values > 50):\n", mask)
print("Values greater than 50:", arr[mask])

# --- Transpose ---
print("\nTransposed array:\n", arr.T)

# --- Universal functions ---
print("\nSquare root of each element:\n", np.sqrt(arr))
print("\nMean of all elements:", np.mean(arr))
print("Standard deviation of all elements:", np.std(arr))
