import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start: int, row_stop: int,
                      column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector) -> list[float]:
    return (np.array(matrix) @ np.array(vector)).tolist()

def matrix_multiply(left, right) -> list[list[float]]:
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix) -> list[list[float]]:
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector) -> list[float]:
    x = np.linalg.solve(np.array(matrix, dtype=float), np.array(vector, dtype=float))
    return np.round(x, 6).tolist()

def tensor_channel_mean(tensor) -> list:
    return np.array(tensor).mean(axis=-1).tolist()

def point_distance(first, second) -> float:
    return float(round(float(np.linalg.norm(np.array(first) - np.array(second))), 6))

