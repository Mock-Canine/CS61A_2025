def next_square(t):
    """
    >>> next_square(0)
    1
    >>> next_square(16)
    25
    >>> next_square(17)
    0
    """
    sqrt_t = t ** 0.5
    if sqrt_t == round(sqrt_t):
        return (round(sqrt_t) + 1) ** 2
    return 0

def sum_sequence(f):
    """
    
    """
    t = f(0)
    total = 0
    while t:
        t, total = f(t), total + t
    return total

def sum_below(f, n):
    """
    >>> sum_below(next_square, 25)
    30
    >>> sum_below(next_square, 4)
    1
    >>> sum_below(next_square, 9)
    5
    >>> sum_below(next_square, 1)
    0
    """
    assert f(n), 'n is not a term of the up-sequence for f'
    # return sum_sequence(lambda x: f(x) % n)
    return sum_sequence(lambda u: f(u) - n and f(u))