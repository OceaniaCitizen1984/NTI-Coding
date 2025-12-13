import numpy as np

matrix = [
    [
        [1, 5, 2],
        [6, 4, 9]
    ],
    [
        [4, 2, 7],
        [5, 9, 8]
    ]
]
"""
Max:
Axis = 1
[
    [6, 5, 9],
    [5, 9, 8]
]

Axis = 2
[
    [5, 9],
    [7, 9]
]

Min:
Axis = 1
[
    [1, 4, 2],
    [4, 2, 7]
]

Axis = 2
[
    [1, 4],
    [2, 5]
]

Mean:
Axis = 1
[
    [3.5 4.5 5.5],
    [4.5 5.5 7.5]
]

Axis = 2
[
    [2.66666667 6.33333333]
    [4.33333333 7.33333333]
]


"""


np_arr = np.array(matrix)


print(f'Maximum: {np_arr.max()}')
print(f'Minimum: {np_arr.min()}')
print(f'Average: {np_arr.mean(axis = 2)}')