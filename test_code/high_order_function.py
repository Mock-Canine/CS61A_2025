from math import sqrt, pow
"""Function as arguments"""
def summation(n, term):
    """General method for summation"""
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total

def cube(x):
    return x*x*x

def sum_cubes(n):
    """Cubes summation up to N
    
    >>> sum_cubes(1)
    1
    >>> sum_cubes(3)
    36
    >>> sum_cubes(5)
    225
    """
    assert n > 0, 'Input number has to be positive'
    return summation(n, cube)

def improve(update, close, guess=1):
    """General method for iterative improvement"""
    while not close(guess):
        guess = update(guess)
    return guess

def golden_update(guess):
    return 1/guess + 1

def square_close_to_successor(guess):
    """I guess the reason to use the function below rather than
    raw expressions is that the close() function in the improve()
    takes only one argument, so 

    def square_close_to_successor(guess, tolerance=1e-5):
        return abs(guess * guess - guess + 1) < tolerance
    
    we have no other choice to implement it(it is a bad behavior to
    assign tolerance to value 1e-5 in the function body because the 
    function is like a black box for funciton users, they have to care
    about the value of tolerance and they can not modify it anymore!!)
    Obviously, we can not modify tolerance in this way, too. 

    And "One function does one single job", the job of approx_eq() is 
    precise.
    """
    return approx_eq(guess * guess, guess + 1) 

def approx_eq(x, y, tolerance=1e-5):
    return abs(x - y) < tolerance

def improve_golden():
    """Improve algorithm for golden ratio"""
    return improve(golden_update, square_close_to_successor)

phi = 1/2 + sqrt(5)/2

def improve_golden_test():
    approx_phi = improve_golden()
    assert approx_eq(phi, approx_phi), 'phi differs from its approximation'


"""Nested function"""
def sqrt(a):
    """The same method to solve the problem

    Calculate the sqrt -> Find the pattern to iterate -> 
    Use the iterative template -> Implement update and close function
    (they should have only one parameter)
    -> New pattern(formula): calculate the average or the approximation

    So we just implement the average() and the approx_eq() at last

    >>> sqrt(1)
    1
    >>> sqrt(16)
    4.000000636692939
    """
    def sqrt_update(x):
        return average(x, a/x)
    def sqrt_close(x):
        return approx_eq(x * x, a)
    return improve(sqrt_update, sqrt_close)

def average(x, y):
    return (x + y)/2


"""Funciton as return value, the concept of function closure"""
def square(x):
    return x * x

def successor(x):
    return x + 1

def compose1(f, g):
    def h(x):
        return f(g(x))
    return h


"""Newton's god damn method

calculate the sqrt of N -> x = sqrt(N) -> the answer of the equation
is also the zero of function f(x) = x ^ 2 - N -> the function zeros 
problem is an iterative imrovement algorithm
"""
def find_zero(f, df):
    def newton_update(x):
        return x - f(x) / df(x)
    
    def near_zero(x):
        return approx_eq(f(x), 0)
    
    return improve(newton_update, near_zero)

def nth_root_of_a(n, a):
    def f(x):
        return pow(x, n) - a
    
    def df(x):
        return n * pow(x, n-1)
    
    return find_zero(f, df)


"""God damn currying"""
def map_to_range(start, end, f):
    """Want to know the range of pow(2, ?) with the domain [0, 10]?
    
    So i think pow() is fixed, 2 is fixed, the domain can be variable
    x(iterate 0->10).

    But!! Exciting Abstraction!! pow(2, ?) -> f(one variable), you do
    not have to think of the number, just the pattern!
    """
    while start < end:
        print(f(start))
        start += 1

def curried_pow(x):
    """I now finish the map_to_range(), so i just want to know how to
    turn pow(2, ?) into a one parameter function, so i choose currying
    """
    def h(y):
        return pow(x, y)
    return h

map_to_range(0, 10, curried_pow(2))


"""Lambda expression"""
def compose1(f, g):
    return lambda x: f(g(x))

f = compose1(lambda x: x * x, lambda y: y + 1)
result = f(12)
