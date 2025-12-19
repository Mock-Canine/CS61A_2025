def max_product(s):
    """Return the maximum product of non-consecutive elements of s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([])                 # The product of no numbers is 1
    1
    """
    if s == []:
        return 1
    else:
        with_first = s[0] * max_product(s[2:])
        without_first = max_product(s[1:])
        if with_first > without_first:
            return with_first
        else:
            return without_first

def trace(f):
    def make_trace(n, m):
        print('sums(' + str(n) + ', ' + str(m) + ')' + 'get called.')
        return f(n, m)
    return make_trace

@trace
def sums(n, m):
    """Return lists that sum to n containing positive numbers up to m that
    have no adjacent repeats.

    >>> sums(5, 1)
    []
    >>> sums(5, 2)
    [[2, 1, 2]]
    >>> sums(5, 3)
    [[1, 3, 1], [2, 1, 2], [2, 3], [3, 2]]
    >>> sums(5, 5)
    [[1, 3, 1], [1, 4], [2, 1, 2], [2, 3], [3, 2], [4, 1], [5]]
    >>> sums(6, 3)
    [[1, 2, 1, 2], [1, 2, 3], [1, 3, 2], [2, 1, 2, 1], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if n == 0:
        return [[]]
    elif n < 0:
        # Notice that the for s in sums(n - first, m), s will not be evaluated if sums(n - first, m) = [], but will be evaluated to [] for [[]]
        return []
    else:
        result = []
        for first in range(1, m + 1):
            # if write if s != [] and s[0] != first, go wrong, because if filter expression returns False, it returns [], [first] + s will not be evaluated
            result += [[first] + s for s in sums(n - first, m) if s == [] or s[0] != first]
        return result 

def fit(total, n):
    """Return whether there are n positive perfect squares that sums to total.

    >>> [fit(4, 1), fit(4, 2), fit(4, 3), fit(4, 4)]  # 1*(2*2) for n=1; 4*(1*1) for n=4
    [True, False, False, True]
    >>> [fit(12, n) for n in range(3, 8)]  # 3*(2*2), 3*(1*1)+3*3, 4*(1*1)+2*(2*2)
    [True, True, False, True, False]
    >>> [fit(32, 2), fit(32, 3), fit(32, 4), fit(32, 5)] # 2*(4*4), 3*(1*1)+2*2+5*5
    [True, False, False, True]
    """
    def f(total, n, k):
        if total == 0 and n == 0:
            return True
        elif total < k * k:
            return False
        else:
            return f(total - k*k, n-1, k) or f(total, n, k+1) 
    return f(total, n, 1)
