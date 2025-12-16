def nearest_prime(n):
    """Returns the nearest prime of n > 5.
    In a tie, returns the larger one
    
    >>> nearest_prime(11)
    11
    >>> nearest_prime(6)
    7
    >>> nearest_prime(14)
    13
    """
    k = 0
    while True:
        if is_prime(n + k):
            return n + k
        if k > 0:
            k = -k
        else:
            k = -k + 1

def is_prime(n):
    """
    >>> is_prime(2)
    True
    >>> is_prime(5)
    True
    >>> is_prime(6)
    False
    >>> is_prime(1)
    False
    """
    i = 2
    if n == 1:
        return False
    while i < n:
        if n % i == 0:
            return False
        i += 1
    return True