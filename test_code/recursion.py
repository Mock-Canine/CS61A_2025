def cascade(n):
    print(n)
    if n >= 10:
        cascade(n // 10)
        print(n)

"""Pay attention to the base case in the following two examples, interesting"""
"""The following example is hard understand because it returns nothing, so it seems 
the recursion just extends but not shrinks, but it does extends and shrinks
"""
def play_alice(n):
    if n == 0:
        print('Bob wins!')
    else:
        play_bob(n - 1)

def play_bob(n):
    if n == 0:
        print('Alice wins!')
    elif n % 2 == 0:
        play_alice(n - 2)
    else:
        play_alice(n - 1)

"""Luhn's algorithm"""
def split(n):
    return n // 10, n % 10

def sum_digits(n):
    if n < 10:
        return n
    else:
        all_but_last, last = split(n)
        return sum_digits(all_but_last) + last

def luhn_sum(n):
    if n < 10:
        return n
    else:
        all_but_last, last = split(n)
        return luhn_sum_double(all_but_last) + last
    
def luhn_sum_double(n):
    all_but_last, last = split(n)
    luhn_digits = sum_digits(2 * last)
    if n < 10:
        return luhn_digits
    else:
        return luhn_sum(all_but_last) + luhn_digits

"""Mutually recrusive example"""
"""I find it important to understand recursion conceptually: recursive leap 
of faith. I want unique_prime_factors() to return the unique prime factors of n, 
so how about find the smallest factor and get the unique prime factors of NEW N, 
and call unique...() again? no_k does this, and base case is then easy to understand: 
we ignore 1 as the unique prime factor, so 1 does not have the unique ones"""
def unique_prime_factors(n):
    """Returns the number of unique prime factors of n
    
    >>> unique_prime_factors(51) # 3 * 17
    2
    """
    k = smallest_factor(n)
    def no_k(n):
        """Returns the number of unique prime factors of n other than k"""
        if n == 1:
            return 0
        elif n % k != 0:
            return unique_prime_factors(n)
        else:
            return no_k(n // k)
    return 1 + no_k(n)

def unique_prime_factors1(n):
    """The importance to learn recursion is to UNDERSTAND the problem first,
    i implement this function easily because i know how to iterate, AND THEN 
    i try to OPTIMIZE it using LAMBDA or HIGHER-ORDER FUNCTION, so i write this 
    version, then MAYBE change it to the version above"""
    k = smallest_factor(n)
    n_undiviable_k = no_k(n, k)
    if n_undiviable_k == 1:
        return 1
    else:
        return 1 + unique_prime_factors1(n_undiviable_k)
    
def smallest_factor(n):
    """Returns the smallest factor of n larger than 1"""
    assert n > 1, 'N should be larger than 1'
    def find_smallest(i):
        if i == n:
            return n
        else:
            if n % i == 0:
                return i
            else:
                return find_smallest(i + 1)
    return find_smallest(2)

def no_k(n, k):
    """Returns the remainder of iterative N // K that 
    can not be divided by K anymore"""
    if n % k != 0:
        return n
    else:
        return no_k(n // k, k)

def streak(n):
    """Returns whether positive n is a dice integer in which
    all the digits are the same
    
    >>> streak(22222)
    True
    >>> streak(4)
    True
    >>> streak(22322)
    False
    >>> streak(922222)
    False
    """
    all_but_last, last = split(n)
    if all_but_last == 0:
        return True
    else:
        if last == all_but_last % 10 and last >= 1 and last <= 6:
            return streak(all_but_last)
        else:
            return False

"""God damn it!!->Just ok!"""
def inverse_cascade(n):
    grow(n)
    print(n)
    shrink(n)

def f_then_g(f, g, n):
    if n:
        f(n)
        g(n)

grow = lambda n: f_then_g(grow, print, n // 10)
shrink = lambda n: f_then_g(print, shrink, n // 10)
"""
higher-order function: simulate general method: grow() and shrink() both call one function 
and another
def grow(n):
    if n // 10 == 0:
        return 
    else:
        grow(n // 10)
        print(n // 10) 
"""

"""Decorator for the count_partitions to trace the tree recursion"""
def trace(f):
    def g(n, m):
        print(f.__name__ + '(' + str(n) + ', ' + str(m) + ') was called')
        result = f(n, m)
        print(f.__name__ + '(' + str(n) + ', ' + str(m) + ') -> ' + str(result))
        return result
    return g    

"""Partitions: tree recursion"""
@trace
def count_partitions(n, m):
    """User input N must be a positive number, but through recursion N->N-M, N may be
    0 or negtive. NOTICE that the case(N-M, M), we just move M from N so get N-M, so 
    N==0 suggests that there is only one partition method: move M from N and the rest(N==0) 
    can not be divided, so return value is 1 rather than 0
    """
    if n == 0:
        return 1
    elif n < 0:
        return 0
    elif m == 0:
        return 0
    else:
        with_m = count_partitions(n-m, m)
        without_m = count_partitions(n, m-1)
        return with_m + without_m

def next_larger_dollar(bill):
    """Returns the next larger bill in order."""
    if bill == 1:
        return 5
    elif bill == 5:
        return 10
    elif bill == 10:
        return 20
    elif bill == 20:
        return 50
    elif bill == 50:
        return 100

def count_dollars_upward(total):
    """Return the number of ways to make change using bills.

    >>> count_dollars_upward(15)  # 15 $1 bills, 10 $1 & 1 $5 bills, ... 1 $5 & 1 $10 bills
    6
    >>> count_dollars_upward(10)  # 10 $1 bills, 5 $1 & 1 $5 bills, 2 $5 bills, 10 $1 bills
    4
    >>> count_dollars_upward(20)  # 20 $1 bills, 15 $1 & $5 bills, ... 1 $20 bill
    10
    >>> count_dollars_upward(45)  # How many ways to make change for 45 dollars?
    44
    >>> count_dollars_upward(100) # How many ways to make change for 100 dollars?
    344
    >>> count_dollars_upward(200) # How many ways to make change for 200 dollars?
    3274
    >>> from construct_check import check
    >>> # ban iteration
    >>> check(SOURCE_FILE, 'count_dollars_upward', ['While', 'For'])
    True
    """
    @trace
    def constrained_count(total, smallest_bill):
        """To use the smallest bill or do not use it. The problem has been divided into two same problem
        of smaller size, and no other cases will appear, SO we can now make sure it can be solved with TREE
        RECURSION. There is no need to think other things, just to make sure only the two possibilities appear"""
        if total == 0:
            return 1
        if total < 0:
            return 0
        if smallest_bill == None:
            return 0
        without_dollar_bill = constrained_count(total, next_larger_dollar(smallest_bill))
        with_dollar_bill = constrained_count(total - smallest_bill, smallest_bill)
        return without_dollar_bill + with_dollar_bill
    return constrained_count(total, 1)

"""sp-18-mt2

Damn! order issue has been automatically solved. Whenever you get stuck and can not come up with a solution, choose a simple example and solve it by hand, i think that will be helpful.
"""
def combo(a, b):
    """Return the smallest integer with all of the digits of a and b (in order)

    >>> combo(531, 432):
    45312
    >>> combo(531, 4321):
    45321
    >>> combo(1234, 9123):
    91234
    >>> combo(0, 321):
    321
    """
    if not a or not b:
        return a + b
    elif a % 10 == b % 10:
        return combo(a // 10, b // 10) * 10 + a % 10
    return min(combo(a // 10, b) * 10 + a % 10, combo(a, b // 10) * 10 + b % 10)

