
import numpy as np

# 1. Generate 3 random decimal numbers
print("Random decimals:")
print(np.random.random(3))

# 2. Generate 5 random integers
print("Random integers:")
print(np.random.randint(1, 100, size=5))

# 3. Generate a 2D random array
print("Random 2D array:")
print(np.random.randint(1, 10, size=(2, 3)))

# 4. Generate reproducible random numbers
rng = np.random.default_rng(42)

print("Random numbers with seed:")
print(rng.random(3))

# 5. Generate random integers using the same generator
print("Random integers with seed:")
print(rng.integers(1, 10, size=5))
