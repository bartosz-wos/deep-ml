import math

def chances(scores):
    if not scores:
        return []
    
    max_score = max(scores)
    exps = [math.exp(x - max_score) for x in scores]
    tot = sum(exps)

    return [e / tot for e in exps]