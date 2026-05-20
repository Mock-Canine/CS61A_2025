self.prompt = ' ' * len(self.prompt)class Place:
    last = None
    def __init__(self, n):
        self.name = n
        # type(self.last) returns the class per se, so you can type(self.last).last
        self.then = Place.last 
        Place.last = self

    def print_history(self):
        print(self.name)
        if self.then is not None:
            self.then.print_history()

class Letter:
    def __init__(self, contents: str):
        self.contents = contents
        self.sent = False

    def send(self):
        if self.sent:
            """print use __str__ method"""
            print(self, 'was already sent.')
        else:
            print(self, 'has been sent.')
            self.sent = True
            """ The display format of this return value evaluated in the interactive session invoke __repr__ method
            If the method is commented, display format will be different
            """
            return Letter(self.contents.upper())

    def __repr__(self):
        return f'Letter({repr(self.contents)})'

    def __str__(self):
        return f'Oops! Letter({repr(self.contents)})'

class Numbered(Letter):
    number = 0
    def __init__(self, contents):
        super().__init__(contents)
        self.number = Numbered.number
        Numbered.number += 1

    def __repr__(self):
        return f'#{self.number}: {super().__repr__()}'

"""See disc7 and corresponding website pages for more interesting cases"""

"""Linked Lists"""
class Link:
    """ I think the rest=empty and branches=[] is a part of abstraction
    The link points to nowhere and a tree which is a leaf"""
    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest
    
    def __repr__(self):
        """
        DRY
        if self is Link.empty:
            return 'Link.empty'
        elif self.rest is Link.empty:
            return f'Link({self.first})'
        else:
            return f'Link({self.first}, {self.rest.__repr__()})'
        """
        if self.rest:
            rest_repr = ', ' + repr(self.rest)
        else:
            rest_repr = ''
        return 'Link(' + repr(self.first) + rest_repr + ')'

    def __str__(self):
        string = '<'
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + '>'

"""The operation on linked list should focus on s is Link.empty and s.rest is Link.empty, because Link.empty has no first and rest attrubutes"""
def range_link(start, end):
    """

    >>> range_link(3, 6)
    Link(3, Link(4, Link(5)))
    """
    if start >= end:
        return Link.empty
    else:
        return Link(start, range_link(start + 1, end))

def map_link(f, s):
    """

    >>> map_link(lambda x: x*x, range_link(3, 6))
    Link(9, Link(16, Link(25)))
    """
    if s is Link.empty:
        return s
    else:
        return Link(f(s.first), map_link(f, s.rest))

def filter_link(f, s):
    """

    >>> filter_link(lambda x: x%2, range_link(3, 6))
    Link(3, Link(5))
    """
    if s is Link.empty:
        return s
    filtered_rest = filter_link(f, s.rest)
    if f(s.first):
        return Link(s.first, filtered_rest)
    else:
        return filtered_rest

def add(s, v):
    """Add V to an ordered link S with no repeats, returning modified S."""
    assert s is not Link.empty, 'You promise you give me an ordered list?'
    if s is Link.empty:
        return Link(v)
    elif s.first < v:
        s.rest = add(s.rest, v)
    elif s.first > v:
        """Like the linked list in C, we do not append the new element before HEAD, but insert it after the HEAD"""
        s.first, s.rest = v, Link(s.first, s.rest)
    return s 

def cycle_link(k, n):
    """Build an n-element linked list that cycles among range(k).

    >>> print(cycle_link(3, 10))
    <0 1 2 0 1 2 0 1 2 0>
    """
    first = Link.empty
    for i in range(n):
        new_link = Link(i % k)
        if first is Link.empty:
            first, last = new_link, new_link
        else:
            last.rest = new_link
            last = new_link
    """Notice: the first do not move, it is the HEAD"""
    return first

"""Better version cycle_link, the better method to CREATE a linked list is to create from TAIL not from HEAD, and then choose the method that fis this priciple(iteration or recursion)"""
def cycle_link_iter(k, n):
    s = Link.empty
    while n > 0:
        n -= 1
        s = Link(n % k, s)
    return s

def slice_link(s, i, j):
    """Return a linked list containing elements from i:j.

    >>> evens = Link(4, Link(2, Link(6)))
    >>> slice_link(evens, 1, 100)
    Link(2, Link(6))
    >>> slice_link(evens, 1, 2)
    Link(2)
    >>> slice_link(evens, 0, 2)
    Link(4, Link(2))
    >>> slice_link(evens, 1, 1) is Link.empty
    True
    """
    if i >= j or s is Link.empty or not j:
        return Link.empty
    elif not i:
        return Link(s.first, slice_link(s.rest, 0, j - 1))
    else:
        return slice_link(s.rest, i - 1, j - 1)

"""Insert linked list is faster than normal list because we do not need to shift over every element after insert index"""
def insert_link(s, x, i):
    """Insert x into linked list s at index i.

    >>> evens = Link(4, Link(2, Link(6)))
    >>> insert_link(evens, 8, 1)
    >>> insert_link(evens, 10, 4)
    >>> insert_link(evens, 12, 0)
    >>> insert_link(evens, 14, 10)
    Index out of range
    >>> print(evens)
    <12 4 8 2 6 10>
    """
    if s is Link.empty:
        print('Index out of range')
    elif s.rest is Link.empty and i == 1:
        s.rest = Link(x)
    elif i == 0:
        s.first, s.rest = x, Link(s.first, s.rest)
    else:
        insert_link(s.rest, x, i - 1)

"""Tree"""
class Tree:
    def __init__(self, label, branches=[]):
        self.label = label
        for branch in branches:
            assert isinstance(branch, Tree)
        self.branches = list(branches)

    def __repr__(self):
        if self.branches:
            branch_str = ', ' + repr(self.branches)
        else:
            branch_str = ''
        return 'Tree({0}{1})'.format(repr(self.label), branch_str)

    def __str__(self):
        """When call str(tree_instance), get a ugly str string, but with print(), the tree structure comes out"""
        return '\n'.join(self.indented())

    def indented(self):
        lines = []
        for b in self.branches:
            for line in b.indented():
                lines.append('  ' + line)
        return [str(self.label)] + lines

    def is_leaf(self):
        return not self.branches

def prune(t, n):
    """Notice the function MODIFY a tree, not CREATE a tree"""
    """Prune all sub-trees whose label is n."""
    t.branches = [b for b in t.branches if b.label != n]
    for b in t.branches:
        prune(b, n)

"""Slides 23-Efficiency"""
def twins(t):
    """Count the pairs of sibling nodes with equal labels.

    >>> t1 = Tree(3, [Tree(4, [Tree(5), Tree(6)]), Tree(4, [Tree(5), Tree(5)])])
    >>> twins(t1)
    2
    >>> twins(Tree(1, [Tree(1, [Tree(2)]), Tree(2, [Tree(2)])]))
    0
    >>> twins(Tree(8, [t1, t1, t1]))
    9
    """
    sums, label_dict = 0, {}
    for b in t.branches:
        sums += twins(b)
        if b.label not in label_dict:
            label_dict[b.label] = 1
        else:
            sums += label_dict[b.label]
            label_dict[b.label] += 1
    return sums

"""Built-in types and built-in functions are your frineds, so if you need to use python in the future, read the dive into Python3 and the formal documentation about these"""
def reverse_other(t):
    """Mutates the tree such that nodes on every other (odd-depth) level
    have the labels of their branches all reversed.

    >>> t = Tree(1, [Tree(2), Tree(3), Tree(4)])
    >>> reverse_other(t)
    >>> t
    Tree(1, [Tree(4), Tree(3), Tree(2)])
    >>> t = Tree(1, [Tree(2, [Tree(3, [Tree(4), Tree(5)]), Tree(6, [Tree(7)])]), Tree(8)])
    >>> reverse_other(t)
    >>> t
    Tree(1, [Tree(8, [Tree(3, [Tree(5), Tree(4)]), Tree(6, [Tree(7)])]), Tree(2)])
    """
    if t.is_leaf():
        return
    labels_of_branches = [b.label for b in t.branches]
    reversed_labels = reversed(labels_of_branches)
    for b, new_label in zip(t.branches, reversed_labels):
        b.label = new_label
        for grandchild in b.branches:
            reverse_other(grandchild)
