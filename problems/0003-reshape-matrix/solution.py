import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    try:
        reshaped_matrix = np.array(a).reshape(new_shape).tolist()
    except ValueError:
        return []
    return reshaped_matrix