def min_positive(*args):
    musbatlar = [son for son in args if son > 0]
    return min(musbatlar, default=None)  # musbat son bo'lmasa None

print(min_positive(-5, 7, 0, 3, 12))  