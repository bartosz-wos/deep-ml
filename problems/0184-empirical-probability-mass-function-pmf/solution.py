from collections import Counter

def empirical_pmf(samples):
    if not samples:
        return []

    tot = len(samples)
    counts = Counter(samples)

    return [(value, counts[value] / tot) for value in sorted(counts)]