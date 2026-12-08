def scores(movies, taste):
    ret = []
    for movie in movies:
        ret.append(sum([x * y for x, y in zip(movie, taste)]))
    return ret
