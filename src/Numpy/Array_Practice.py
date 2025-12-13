import numpy as np
import random as rand

list_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
           ]

vector = [3, 8, 9]
result = 0
results = []

for row in list_2d:
    for val in vector:
        result += row[vector.index(val)] * val
    
    results.append(result)

print(results)
# last_col = [row[2] for row in list_2d]

# print(last_col)

# x_2d = np.array([
#     [1,2,3,4,5],
#     [6, 7, 8, 9, 10],
#     [11, 12, 13, 14, 15]])

# y_2d = np.array([
#     [1,2,3,4,5],
#     [6, 7, 8, 9, 10],
#     [11, 12, 13, 14, 15]])

# print(f'Numpy Array x: {x_2d[:]}')

# x_2d.sort()
# print(f'Numpy Array y: {y_2d[:]}')

# z_3d = x_2d * y_2d

# print(f'After Multiplication: {z_3d[:]}')



