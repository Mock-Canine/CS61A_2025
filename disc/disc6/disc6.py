def gen_fib():
    """
    next(filter(lambda n: n > 2025, gen_fib()))
    """
    n, add = 0, 1
    while True:
        yield n
        n, add = n + add, n

def differences(t):
    """Yield the differences between adjacent values from iterator t.

    >>> list(differences(iter([5, 2, -100, 103])))
    [-3, -102, 203]
    >>> next(differences(iter([39, 100])))
    61
    """
    first = next(t)
    second = first
    for p in t:
        first, second = second, p
        yield second - first
