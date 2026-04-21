import matplotlib.pyplot as plt
import numpy as np

# Input sizes
n = np.array([10, 100, 1000, 5000, 10000])

# Theoretical time complexities
bubble = n**2
merge = n * np.log2(n)

# Plot
plt.figure(figsize=(10, 6))
plt.plot(n, bubble, label="Bubble Sort (n²)", marker='o')
plt.plot(n, merge, label="Merge Sort (n log n)", marker='o')

# Labels and title
plt.xlabel("Input Size (n)")
plt.ylabel("Operations (theoretical units)")
plt.title("Bubble Sort vs Merge Sort Time Complexity")
plt.legend()
plt.grid(True)

plt.show()
