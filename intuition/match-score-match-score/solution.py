def match(taste, movie):
    ret = 0
    for x, y in zip(taste, movie):
        ret += x * y
    
    return ret
