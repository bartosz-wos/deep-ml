import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    raw_probs = []
    for feature_vector in features:
        z = sum(f * w for f, w in zip(feature_vector, weights)) + bias
        raw_probs.append(1 / (1 + math.exp(-z)))
    
    mse = sum((p - y) ** 2 for p, y in zip(raw_probs, labels)) / len(labels)

    probs = [round(p, 4) for p in raw_probs]
    mse = round(mse, 4)
    return probs, mse