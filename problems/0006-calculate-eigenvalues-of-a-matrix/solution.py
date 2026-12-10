import math

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a, b = matrix[0]
    c, d = matrix[1]

    trace = a + d
    det = a * d - b * c
    dis = trace ** 2 - 4 * det

    if det < 0:
        raise ValueError('Complex eigenvalues')
    
    sqrt_dis = math.sqrt(dis)
    lambda1 = (trace + sqrt_dis) / 2
    lambda2 = (trace - sqrt_dis) / 2

    return [lambda1, lambda2]