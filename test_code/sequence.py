"""One way to think of base cases is WAHT recursive calls lead to these cases and what the values of base cases mean.
By the way, i think we should also think of the corner cases of user input.
Tightest base cases->simple enough to deal with immediately"""
"""Find perfect numbers"""
from operator import add
def perfect(n):
    return sum_of_divisors(n) == n

def sum_of_divisors(n):
    return reduce(add, divisors_of(n), 0)

def reduce(reduce_fn, s, initial):
    reduced = initial
    for x in s:
        reduced = reduce_fn(reduced, x)
    return reduced

def divisors_of(n):
    divides_n = lambda x: n % x == 0
    return [1] + keep_if(divides_n, range(2, n))

def keep_if(filter_fn, s):
    return [x for x in s if filter_fn(x)]

def large(s, n):
    """Returns the sublist of positive numbers s with the 
    largest sum that is less than or equal to n.
    """
    if s == []:
        """Understand the base case conceptually, think of the 
        state of S, N to reach the case: [] does not have sublist
        """
        return []
    elif s[0] > n:
        return large(s[1:], n)
    else:
        first = s[0]
        with_s0 = [first] + large(s[1:], n - first)
        without_s0 = large(s[1:], n)
        if sum(with_s0) > sum(without_s0):
            return with_s0
        else:
            return without_s0

"""Pay attention to the two problems below, i initially want to implement sums() with the
same method(include sth and not include sth) as partition(), but i run partiton(3, 3), i get
3!! But the list sums(3) returns obviously includes 4 elements, so i notice there is some 
differences. 

And at last, i review the park(), i find that the three are all cases of TREE RECURSION!! Just
EXTEND the for loop in the sums() into:
    result = [first==1 case] + [first==2 case] + ...  => the same format as the partition() and park()
with N-1 branches. 

And why sums() and park() have more than 2 branches?? review the partition()
    partition(n, m) --> partition(n-m, m)
                    --> partition(n, m-1)
So notice M is decreasing and that means I WILL NOT SPLIT M FROM N ANYMORE. I just split at most M-1 from N. And 
that means there is no POSSIBILITY to choose M when dealing with partition(n, m-1). John Denero has sayed:
    TREE RECURSION IS TO FIND POSSIBILITIES OF PROBLEM

So for partition(), the part splited becomes smaller and smaller; but for sums(), the list has order([1, 2] is different
from [2, 1]), so i get multiple possibilities in each turn.
"""    
"""Recursion + Lists"""
def sums(n: int) -> list[list[int]]:
    """
    >>> sums(1)
    [[1]]
    >>> sums(2)
    [[1, 1], [2]]
    >>> sums(3)
    [[1, 1, 1], [1, 2], [2, 1], [3]]
    """
    """
    result = []
    for first in range(1, n):
        result = result + [[first] + rest for rest in sums(n - first)]
    return result + [[n]]
    """
    """Cryptic, just write the code above and then try to turn it into this"""
    return [[first] + rest for first in range(1, n) for rest in sums(n - first)] + [[n]]

"""Park example"""
def count_park(n):
    """Count the ways to park cars and motorcycles in n adjacent spots.
    
    >>> count_park(1)
    2
    >>> count_park(2)
    5
    """
    if n < 0:
        return 0
    elif n == 0:
        return 1
    else:
        return count_park(n - 1) + count_park(n - 1) + count_park(n - 2)

def park(n):
    """See slides of 12-Container of 2025Fall, think of the COUNT version if struggling"""
    """Return the ways to park cars and motorcycles in n adjacent spots.
    >>> park(1)
    ['%', '.']
    >>> park(2)
    ['%%', '%.', '.%', '..', '<>']
    >>> len(park(4)) # some examples: '<><>', '.%%.', '%<>%', '%.<>'
    29
    """
    if n < 0:
        return []
    elif n == 0:
        return ['']
    else:
        return ['%'+s for s in park(n-1)] + ['.'+s for s in park(n-1)] + ['<>'+s for s in park(n-2)]

"""Dictionary"""
def index(keys, values, match):
    """Returns a dictionary from keys k to a list of values v for which
    match(k, v) is a true value
    
    >>> index([7, 9, 11], range(30, 50), lambda k, v: v % k == 0)
    {7: [35, 42, 49], 9: [36, 45], 11: [33, 44]}
    """
    return {k: [v for v in values if match(k, v)] for k in keys}

"""Building lists with Append"""
def sums(n, m):
    """Return lists that sum to N containing positive numbers up to M that have no adjacent repeats, for N > 0 and M > 0.
    >>> sums(3, 3)
    [[1, 2], [2, 1], [3]]
    >>> sums(2, 1)
    []
    >>> sums(1, 1)
    [[1]]
    >>> sums(2, 3)
    [[2]]
    >>> sums(5, 2)
    [[2, 1, 2]]
    >>> sums(5, 3)
    [[1, 3, 1], [2, 1, 2], [2, 3], [3, 2]]
    """
    if n == 0:
        return [[]]
    elif n < 0:
        return []
    else:
        result = []
        for first in range(1, m+1):
            result = result + [[first] + rest for rest in sums(n-first, m) if not rest or first != rest[0]]   
        return result

"""Representation - Slides21"""
def make_change(amount, coins):
    """Return a list of coins that sum to amount, preferring the smallest coins available and placing the smallest coins first in the returned list"""
    if amount < 0 or (amount > 0 and not coins):
        return None
    elif amount == 0:
        return []
    coin_min = min(coins)
    coins_rm = remove(coins, coin_min)
    """
    use_min = make_change(amount - coin_min, coins_rm)
    use_min_n = make_change(amount, coins_rm)
    if use_min is not None:
        return [coin_min] + use_min
    elif use_min_n is not None:
        return use_min_n
    return None
    """
    use_min = make_change(amount - coin_min, coins_rm)
    if use_min is not None:
        return [coin_min] + use_min
    return make_change(amount, coins_rm)


def remove(dictionary, key):
    assert dictionary, 'Dictionary should not be empty'
    assert key in dictionary.keys(), 'Invalid key'
    new_dict = dict(dictionary)
    new_dict[key] -= 1
    if new_dict[key] == 0:
        new_dict.pop(key)
    return new_dict



