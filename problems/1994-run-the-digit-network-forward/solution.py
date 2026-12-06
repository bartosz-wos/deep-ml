import numpy as np


def digit_network_forward(image, weights, biases):
    a = np.array(image, dtype=float).flatten()

    for W, b in zip(weights, biases):
        z = np.array(W, dtype=float) @ a + np.array(b, dtype=float)
        a = 1.0 / (1.0 + np.exp(-z))
    
    activations = [round(float(val), 4) for val in a]
    digit = int(np.argmax(a))

    return activations, digit
