"""Rational Numbers"""
"""Constructor and Selector, fit the condition of rational numbers: numer(x) / denom(x) == n / d, FIRST LAYER"""
def rational(n, d):
    return [n, d]

def numer(x):
    return x[0]

def denom(x):
    return x[1]

"""Behaviors just using constructor and selectors, but just knows rational(n, d)->output a rational number,
we don't care the implemention, just care the interface and output HIGHER LAYER""" 
def add_rationals(x, y):
    nx, dx = numer(x), denom(x)
    ny, dy = numer(y), denom(y)
    return rational(nx * dy + ny * dx, dx * dy)

def mul_rationals(x, y):
    return rational(numer(x) * numer(y), denom(x) * denom(y))

def print_rational(x):
    print(numer(x), '/', denom(x))

def rationals_are_equal(x, y):
    return numer(x) * denom(y) == numer(y) * denom(x)

"""TOP LAYER->just use the behavior functions, treat rational numbers as A WHOLE, ABSTRACTION BARRIER SHOULD
NEVER EVER BE BROKEN!!"""

"""Tree"""
def tree(root_label, branches=[]):
    for branch in branches:
        assert is_tree(branch), 'branches must be trees'
    return [root_label] + list(branches)

def label(tree):
    return tree[0]

def branches(tree):
    return tree[1:]

def is_tree(tree):
    # tree at least has a root label
    if type(tree) != list or len(tree) < 1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True

def is_leaf(tree):
    return not branches(tree)


"""Fib_tree"""
def fib_tree(n):
    if n == 0 or n == 1:
        return tree(n)
    else:
        left, right = fib_tree(n - 2), fib_tree(n - 1)
        fib_n = label(left) + label(right)
        return tree(fib_n, [left, right])

def count_leaves(tree):
    if is_leaf(tree):
        return 1
    else:
        return sum([count_leaves(b) for b in branches(tree)])

def leaves(tree):
    """Return a list containing the leaf labels of a tree.

    >>> leaves(fib_tree(5))
    [1, 0, 1, 0, 1, 1, 0, 1]
    """
    if is_leaf(tree):
        return [label(tree)]
    else:
        # useful sum() usage
        return sum([leaves(b) for b in branches(tree)], []) 

"""Function that creates a tree from another tree is often recursive"""
def increment_leaves(t):
    """Return a tree like t but with leaf labels incremented"""
    if is_leaf(t):
        return tree(label(t) + 1)
    else:
        bs = [increment_leaves(b) for b in branches(t)]
        return tree(label(t), bs)

def increment(t):
    """Return a tree like t but with all labels incremented.
    Like the sums() in sequence.py, the operation behavior fo base cases and recursive 
    calls are the same(sums(): choose arbitrary numbers less than N, then append [[n]])
    , and recursive calls can handle this, so no explicit base case
    """
    return tree(label(t) + 1, [increment(b) for b in branches(t)])

"""Count_paths"""
def count_paths(t, total):
    """Return the number of paths from the root to any node in tree t for which the la    
    bels along the path sum to total, LABEL is not always positive, so keep count until
    reaching leaves
    >>> t = tree(3, [tree(-1), 
    ...              tree(1, [tree(2, [tree(1)]),
    ...                       tree(3)]), 
    ...              tree(1, [tree(-1)])])
    >>> count_paths(t, 4)
    2
    """
    if total == label(t):
        found = 1
    else: 
        found = 0
    return found + sum([count_paths(b, total - label(t)) for b in branches(t)])

"""Example about tree recursion"""
def profit(t):
    """Return the max profit of the whole tree T, if you use a node, you can not use its parent or children.

    >>> t = tree(2, [tree(3), tree(4, [tree(5)])])
    >>> profit(t)
    8
    >>> t = tree(2)
    >>> profit(t)
    2
    """
    def helper(t, use_parent):
        if use_parent:
            return sum([helper(b, False) for b in branches(t)])
        else:
            use_self = label(t) + sum([helper(b, True) for b in branches(t)])
            use_self_n = sum([helper(b, False) for b in branches(t)])
            return max(use_self, use_self_n)
    return helper(t, False)

"""Disc5 implementation"""
def has_path(t, p):
    """Return whether tree t has a path from the root with labels p.

    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> has_path(t1, [5, 6])        # This path is not from the root of t1
    False
    >>> has_path(t2, [5, 6])        # This path is from the root of t2
    True
    >>> has_path(t1, [3, 5])        # This path does not go to a leaf, but that's ok
    True
    >>> has_path(t1, [3, 5, 6])     # This path goes to a leaf
    True
    >>> has_path(t1, [3, 4, 5, 6])  # There is no path with these labels
    False
    """
    if p == [label(t)]:  # when len(p) is 1
        return True
    elif label(t) != p[0]:
        return False
    else:
        for b in branches(t):
            if has_path(b, p[1:]):
                return True
        return False

def find_path(t, x):
    """
    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> find_path(t1, 5)
    [3, 5]
    >>> find_path(t1, 4)
    [3, 4]
    >>> find_path(t1, 6)
    [3, 5, 6]
    >>> find_path(t2, 6)
    [5, 6]
    >>> print(find_path(t1, 2))
    None
    """
    if label(t) == x:
        return [label(t)]
    for b in branches(t):
        path = find_path(b, x)
        if path:
            return [label(t)] + path
    return None

"""Label: takes in and  returns a tree | for loop"""
def only_paths(t, n):
    """Return a tree with only the nodes of t along paths from the root to a leaf of t
    for which the node labels of the path sum to n. If no paths sum to n, return None.

    """
    """
    if label(t) == n and is_leaf(t):
        return t
    new_branches = [only_paths(b, n - label(t)) for b in branches(t)]
    if any(new_branches):
        return tree(label(t), [b for b in new_branches if b])
    """
    """
    if label(t) == n and is_leaf(t):
        return t
    new_branches = []
    is_path = False
    for b in branches(t):
        if only_paths(b, n-label(t)):
            new_branches.append(b)
    if is_path:
        return tree(label(t), new_branches)
    """
    if label(t) == n and is_leaf(t):
        return t
    bs = [b for b in filter(lambda b: b, map(lambda b: only_paths(b, n - label(t)), branches(t)))]
    if bs:
        return tree(label(t), bs)

"""Iterator example"""
def palindrome(s):
    """Return whether s is the same backward and forward.

    >>> palindrome([3, 1, 4, 1, 5])
    False
    >>> palindrome([3, 1, 4, 1, 3])
    True
    >>> palindrome('seveneves')
    True
    >>> palindrome('seve neves')   
    False
    """
    """
    return list(s) == list(reversed(s))
    """
    return all([a == b for a, b in zip(s, reversed(s))])

"""Make Path from 16-iterator"""
"""NOTICE that the has_path(), find_path(), only_path() can be implemented by FOR loop better than list comprehension, BECAUSE the process of the current recursive call is related to the return value of NEXT recursive call. In brief, we need IF ELSE
clause, but list comprehension can only filter all the branches and evaluate to the map expression. You will use list comprehension twice, one for filter, another for process branches in different cases, and you can not handle more than 3 kinds of branches!!!"""
"""For example, i write a function which takes in a tree T and i want to process itand return a new tree. If label(b) == 1, then ignore it; If label(b) == 5, then double the label and receive it as a new branch of my tree; If label(b) == 9, then trible the label and receive. So apply the method below"""

"""So, use FOOR LOOP every time you need IF ELSE clause, and to RETURNS a tree you need a [] before the loop"""
"""Update the Solution to the problem.
    1. Need to choose some branches based on the ATTRIBUTES of the branches(is label(b) == some_value?)  -->  [b for b in branches(t) if label(b) == some_value]
                                                                                                         -->  [b for b in filter(lambda b: label(b) == value, branches(t))]
    2. Need to choose some branches based on the RETURN VALUE of the recursive call(recursive_call(b) == True?) 
                                                                                                         -->  [b for b in filter(fil_func, map(recursive_call, branches(t)))]
                                                                                                         -->  bs = map(recursive_call, branches(t))
                                                                                                              for b in filter(fil_func, bs):
                                                                                                                ...
    3. Need to apply MULTIPLE operations on DIFFERENT branches(for some, double the label, others triple the label)
                                                                                                         --> for b in branches(t):
                                                                                                                if label(b) == 'Damn':
                                                                                                                    ...
                                                                                                                else:
                                                                                                                    ...
                                                                                                         --> bs = map(recursive_call, branches(t))
                                                                                                             for b in bs:
                                                                                                                if ...:
                                                                                                                    ...
                                                                                                                else:
                                                                                                                    ...
So list_comprehension --> map_expression, filter_expression
   built-in function  --> map(), filter()
"""                                                                                                                    

"""Label: takes in and returns a tree | for loop"""
def make_path(t, p):
    """Returns a tree with the fewest nodes that contains all the paths in T as well as P
    >>> make_path(tree(3), [3])
    [3]
    >>> make_path(tree(3, [tree(2)]), [3])
    [3, [2]]
    >>> make_path(tree(3, [tree(2)]), [3, 2])
    [3, [2]]
    >>> make_path(tree(3), [3, 2])
    [3, [2]]
    >>> make_path(tree(3, [tree(2)]), [3, 2, 5])
    [3, [2, [5]]]
    >>> make_path(tree(3, [tree(4), tree(5, [tree(6), tree(7)])]), [3, 4, 8, 9])
    [3, [4, [8, [9]]], [5, [6], [7]]]
    """
    """
    if p == [label(t)]:
        return t
    branch_match = [b for b in branches(t) if label(b) == p[1]]
    if not branch_match:
        return tree(label(t), branches(t) + [make_path(tree(p[1]), p[1:])])
    else:
        return tree(label(t), [b for b in branches(t) if label(b) != p[1]] + [make_path(branch_match[0], p[1:])])
    """
    assert p[0] == label(t), 'Impossible'
    if len(p) == 1:
        return t
    new_branches = []
    found_p1 = False
    for b in branches(t):
        if label(b) == p[1]:
            new_branches.append(make_path(b, p[1:]))
            found_p1 = True
        else:
            new_branches.append(b)
    if not found_p1:
        new_branches.append(make_path(tree(p[1]), p[1:]))
    return tree(label(t), new_branches)

"""Hw04_exam_practice"""

def exp_tree(values):
    """Returns the exponential tree that can be made from VALUES with the greatest possible root label"""
    if len(values) == 1:
        return tree(value[0])
    else:
        def tree_at_split(i):
            base = exp_tree(values[:i])
            exponent = exp_tree(values[i:])
            return tree(label(base)**label(exponent), [base, exponent])
        trees = [tree_at_split(i) for i in range(1, len(values))]
        return max(trees, key=label)

"""Both work for max_exponentiation, but only the SECOND works for tree construct, because the elements of the ORIGINAL list should be the LABEL of LEAVES of the tree, so just divide it, do not aggregate the original list"""
def max_expo(values):
    if len(values) == 1:
        return values[0]
    else:
        use = max_expo([values[0]**values[1]] + values[2:])
        use_n = values[0]**max_expo(values[1:])
        return max(use, use_n)

def max_expo_tree(values):
    if len(values) == 1:
        return values[0]
    else:
        def values_split(i):
            base = max_expo_tree(values[:i])
            exponent = max_expo_tree(values[i:])
            return base**exponent
        splits = [values_split(i) for i in range(1, len(values))]
        return max(splits)

"""More tree practive -- Slides 17"""
"""Label: takes in and  returns a tree | for loop"""
"""Solution for this problem(also for this label)
    1. initial choice: what branches should i explore?     all the branches
    2. recursive call for each option:     for each branch, apply exclude(b, x)
    3. combine the results: define a new branch list, if label(b) == x, extend the branches of b; else append the b per se
    4. return value: construct a tree by label(t) and the new branches
    """
def exclude(t, x):
    """Return a tree with the non-root nodes of tree T labeled anything but X.

    >>> exclude(tree(1, [tree(2)]), 2)
    [1]
    >>> exclude(tree(1, [tree(2, [tree(5)])]), 2)
    [1, [5]]
    >>> exclude(tree(1, [tree(2), tree(5)]), 2)
    [1, [5]]
    """
    if is_leaf(t):
        return t
    new_branches = []
    """
    filter_branches = map(lambda b: exclude(b, x), branches(t))
    for b in filter_branches
    """
    for b in branches(t):
        if label(b) == x:
            new_branches.extend(branches(exclude(b, x)))
        else:
            new_branches.append(exclude(b, x))
    return tree(label(t), new_branches)


def prune_leaves(t, vals):
    """Return a version of t with all leaves that have a label
    that appears in vals removed.  Return None if the entire tree is
    pruned away.

    >>> t = tree(2)
    >>> print(prune_leaves(t, (1, 2)))
    None
    >>> numbers = tree(1, [tree(2), tree(3, [tree(4), tree(5)]), tree(6, [tree(7)])])
    >>> print_tree(numbers)
    1
      2
      3
        4
        5
      6
        7
    >>> print_tree(prune_leaves(numbers, (3, 4, 6, 7)))
    1
      2
      3
        5
      6
    """
    if is_leaf(t) and (label(t) not in vals):
        return t
    elif not is_leaf(t):
        bs = [b for b in filter(lambda x: x, map(lambda b: prune_leaves(b, vals), branches(t)))]
        return tree(label(t), bs)
    
def balanced(t):
    """Checks if each branch has same sum of all elements and
    if each branch is balanced.

    >>> t = tree(1, [tree(3), tree(1, [tree(2)]), tree(1, [tree(1), tree(1)])])
    >>> balanced(t)
    True
    >>> t = tree(1, [t, tree(1)])
    >>> balanced(t)
    False
    >>> t = tree(1, [tree(4), tree(1, [tree(2), tree(1)]), tree(1, [tree(3)])])
    >>> balanced(t)
    False
    """
    return is_leaf(t) or (max(map(sum_tree, branches(t))) == min(map(sum_tree, branches(t))) and all([balanced(b) for b in branches(t)]))

