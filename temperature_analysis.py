# Task --- 1

import numpy as np
import time


temps_celsius = np.array([22,25,28,24,26])
temps_fahrenheit = temps_celsius * 1.8 + 32
print("Celsius:",temps_celsius)
print("Fahrenheit:",temps_fahrenheit)

avg = np.mean(temps_fahrenheit)
avg = np.round(avg, 1)

print("Average Fahrenheit:",avg)



# Task --- 2

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

range_np = np.max(scores) - np.min(scores)

print("Shape:",scores.shape)
print("Total elements:",len(scores))
print("Highest score:",np.max(scores))
print("Lowest score:",np.min(scores))
print("Range:",range_np)


# Task --- 3

np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))

# time - numpy
start_np = time.time()
sum_np = np.sum(np_array)
end_np = time.time()

# time - python list
start_py = time.time()
sum_py = sum(py_list)
end_py = time.time()

np_time = end_np - start_np


py_time = end_py - start_py

print("NumPy sum:",sum_np)
print("Python sum:",sum_py)

print(f"NumPy time: {np_time:.4f} seconds")
print(f"Python time:{py_time:.4f} seconds")

speed = py_time / np_time
print(f"Numpy is {speed:.1f}x faster")