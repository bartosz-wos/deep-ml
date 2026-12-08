import numpy as np

def kernel_function(x1, x2):
    return float(np.array(x1) @ np.array(x2))
