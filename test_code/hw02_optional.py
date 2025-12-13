def parabola(x):
    """A parabola function (for testing the again function)."""
    return (x-3) * (x-6)
def vee(x):
    """A V-shaped function (for testing the again function)."""
    return abs(x-2)
def again(f):
    """Return the smallest non-negative integer n such that f(n) == f(m) for some m < n.
    >>> again(parabola) # parabola(4) == parabola(5)
    5
    >>> again(vee) # vee(1) == vee(3)
    3
    """
    n = 1
    while True:
        m = 0
        while m + 1 < n:
            if f(m + 1) == f(n):
                return n
            m += 1
        n = n + 1

def tik(tok):
    """
    Docstring for tik
    
    :param tok: Description
    >>> tik(5)(6)
    5 6
    """
    def insta(gram):
        print(tok, gram)

    return insta

"""In interactive interpreter:

6
5 None
7
None None
"""
tik(tik(5)(print(6)))(print(7))