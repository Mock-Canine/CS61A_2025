"""Implement repr()(for interpreter) and str()(for human to read)"""
"""The result of calling repr() on a value is what Python prints in INTERACTIVE session"""
"""The result of calling str() ... using print() function()(but without quotes)"""
"""repr() ignore the __repr__ attribute of the instance, only use the attributes of the CLASS"""
def repr(x):
    return type(x).__repr__(x)

"""str() perform just like repr(), but if __str__ attribute is not found, use repr string"""

class Ratio:
    def __init__(self, n, d):
        self.numer = n
        self.denom = d

    def __repr__(self):
        return 'Ratio({0}, {1})'.format(self.numer, self.denom)

    def __str__(self):
        return '{0}/{1}'.format(self.numer, self.denom)

    """Type dispatching -> how to interact with different types of objects"""
    def __add__(self, other):
        if isinstance(other, int):
            n = self.numer + self.denom * other
            d = self.denom
        elif isinstance(other, Ratio):
            n = self.numer * other.denom + self.denom * other.numer
            d = self.denom * other.denom
        elif isinstance(other, float):
            """Type conversion -> another way to interact"""
            return float(self) + other
        g = gcd(n, d)
        return Ratio(n//g, d//g)
    
    """If the components being added can change their positions"""
    __radd__ = __add__
    
    """The add(), float() just invoke the methods of the class of the objects"""
    def __float__(self):
        return self.numer/self.denom

def gcd(n, d):
    while n != d:
        n, d = min(n, d), abs(n-d)
    return n
