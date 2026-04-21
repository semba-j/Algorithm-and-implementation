import matplotlib.pyplot as plt
import numpy as np

# Input sizes
n = np.array([10, 100, 1000, 5000, 10000])

# Bubble sort time complexity: n^2
bubble = n**2

# Plot
plt.figure(figsize=(10, 6))
plt.plot(n, bubble, marker='o', color='red', label="Bubble Sort (n²)")

# Labels and title
plt.xlabel("Input Size (n)")
plt.ylabel("Operations (theoretical units)")
plt.title("Bubble Sort Time Complexity (n²)")
plt.grid(True)
plt.legend()

plt.show()

