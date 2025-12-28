"""Yield: provide one solution to the problem each time"""
"""Just think of yield like a special return statement, and generator function like a special function, no magic, the function just stop at the yield statement"""
def countdown(k):
    if k > 0:
        yield k
        """The same as yield from
        Each time run this line, invoke the __next__ method of the generator 
        by countdown(k-1)
        for i in countdown(k-1):
            yield i
        """
        yield from countdown(k-1)
    else:
        yield 'Blast off'

def prefixes(s):
    if s:
        yield from prefixes(s[:-1])
        # try comment the following line
        yield s

"""Two list versions"""
def prefixes_list_one(s):
    if s:
        """For a tree, list comprehension can handle a leaf because the branches of a leaf is [] by default, not None"""
        return [s for s in prefixes_list_one(s[:-1])] + [s]
    else:
        return []

def prefixes_list_two(s):
    result = []
    if s:
        for x in prefixes_list_two(s[:-1]):
            result.append(x)
        result.append(s)
    return result

def substrings(s):
    if s:
        yield from prefixes(s)
        yield from substrings(s[1:])

def list_partitions(n, m):
    if n == 0:
        return [[]]
    elif n < 0 or m == 0:
        return []
    else:
        with_m = [p + [m] for p in list_partitions(n-m, m)]
        without_m = list_partitions(n, m-1)
        return with_m + without_m

def print_partitions(n, m):
    if n < 0 or m == 0:
        return []
    else:
        exact_match = []
        if n == m:
            exact_match = [str(m)]
        with_m = [p + ' + ' + str(m) for p in print_partitions(n-m, m)]
        without_m = print_partitions(n, m-1)
        return exact_match + with_m + without_m

"""Generator version -> lazy computation, get rid of list operation, I can get the top 10 of partitions for partition(60, 50)(966370 possibilities)"""

def print_partitions_lazy(n, m):
    if n > 0 and m > 0:
        if n == m:
            yield str(m)
        """Invoke the function always returns a generator because it is a generator function, when for loop invoke the __next__ method on generator whose parameter is (-1, 0),it yields nothing! But for loop will not crash, because the return value of the print_...() is a generator, not None"""
        for p in print_partitions_lazy(n-m, m):
            yield p + ' + ' + str(m)
        yield from print_partitions_lazy(n, m-1)

"""Better version of partition, just consider each possibilities and yield it"""
def partition_gen(n, m):
    """Yield the partitions of n using parts up to size m.

    >>> for partition in sorted(partition_gen(6, 4)):
    ...     print(partition)
    1 + 1 + 1 + 1 + 1 + 1
    1 + 1 + 1 + 1 + 2
    1 + 1 + 1 + 3
    1 + 1 + 2 + 2
    1 + 1 + 4
    1 + 2 + 3
    2 + 2 + 2
    2 + 4
    3 + 3
    """
    assert n > 0 and m > 0
    if n == m:
        yield str(m)    
    if n - m > 0:
        for p in partition_gen(n-m, m):
            yield p + ' + ' + str(m)
    if m > 1:
        yield from partition_gen(n, m-1)

def squares(total, k):
    """Yield the ways in which perfect squares greater or equal to k*k sum to total.

    >>> list(squares(10, 1))  # All lists of perfect squares that sum to 10
    [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [4, 1, 1, 1, 1, 1, 1], [4, 4, 1, 1], [9, 1]]
    >>> list(squares(20, 2))  # Only use perfect squares greater or equal to 4 (2*2).
    [[4, 4, 4, 4, 4], [16, 4]]
    """
    assert total > 0 and k > 0
    if total == k * k:
        yield [total]
    elif total > k * k:
        for s in squares(total-k*k, k):
            yield s + [k*k]
        yield from squares(total, k + 1)

"""Yield park -- slides generator"""
def park(n):
    if n > 0:
        if n == 1:
            yield '%'
            yield '.'
        elif n == 2:
            yield '<>'
        for p in park(n - 1):
            yield '%' + p
            yield '.' + p
        for p in park(n - 2):
            yield '<>' + p

def stair_ways(n):
    """
    Yield all the ways to climb a set of n stairs taking
    1 or 2 steps at a time.

    >>> list(stair_ways(0))
    [[]]
    >>> s_w = stair_ways(4)
    >>> sorted([next(s_w) for _ in range(5)])
    [[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
    >>> list(s_w) # Ensure you're not yielding extra
    []
    """
    if n == 0:
        yield []
    if n == 1: 
        yield [1]
    else:
        for p in stair_ways(n - 1):
            yield [1] + p
        """Notice that the [] yield by stair_ways(0) is bound to p, so this for loop is still useful fot n == 2"""
        for p in stair_ways(n - 2):
            yield [2] + p
