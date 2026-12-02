# Small expressions

def f(x):
    return x + 1
def g(x):
    return 2 * x - 1
def h(x, y):
    return int(str(x) + str(y))

class Number:
    def __init__(self, value):
        self.value = value

    def calls(self):
        return 0

    def __str__(self):
        return str(self.value)

class Call:
    """A call expression."""
    def __init__(self, f, operands):
        self.f = f
        self.operands = operands
        self.value = f(*[e.value for e in operands])

    def calls(self):
        return 1 + sum([o.calls() for o in self.operands])

    def __str__(self):
        return f'{self.f.__name__}({",".join([str(o) for o in self.operands])})'

def smalls(n):
    if n == 0:
        return [Number(5)]
    else:
        results = []
        for operand in smalls(n-1):
            results.append(Call(f, [operand]))
            results.append(Call(g, [operand]))
        for k in range(n):
            for first in smalls(k):
                for second in smalls(n-k-1):
                    if first.value > 0 and second.value > 0:
                        results.append(Call(h, [first, second]))
        return results

def print_smallest():
    result = []
    for i in range(10):
        result.extend([e for e in smalls(i) if e.value == 2026])

    for e in result:
        print(e, '->', e.value, 'has', e.calls(), 'calls')

def tests():
    """

    >>> n = Number(5)
    >>> print(n)
    5
    >>> n.value
    5
    >>> Call(f, [n]).value
    6

    >>> c = Call(h, [Call(g, [Call(f, [n])]), n])
    >>> c.value
    115
    >>> c.calls()
    3
    """
