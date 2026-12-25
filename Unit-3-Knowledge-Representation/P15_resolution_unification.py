# Practical 15: Resolution and Unification in FOL

# Terms are tuples; strings starting with "?" are variables.
# A literal is (positive, (predicate, arg...)).
def walk(t, s):
    while isinstance(t, str) and t in s:
        t = s[t]
    return t


def unify(a, b, s):
    a, b = walk(a, s), walk(b, s)
    if a == b:
        return s
    if isinstance(a, str) and a.startswith("?"):
        return {**s, a: b}
    if isinstance(b, str) and b.startswith("?"):
        return {**s, b: a}
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        for x, y in zip(a, b):
            s = unify(x, y, s)
            if s is None:
                return None
        return s
    return None


def subst(atom, s):
    return tuple(walk(t, s) for t in atom)


def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0]:
                s = unify(l1[1], l2[1], {})
                if s is not None:
                    rest = (c1 - {l1}) | (c2 - {l2})
                    yield frozenset((sign, subst(a, s)) for sign, a in rest)


def prove(kb, goal):
    negated = frozenset({(False, goal)})
    clauses, frontier = set(kb) | {negated}, [negated]
    while frontier:
        current = frontier.pop(0)
        for other in list(clauses):
            for r in resolve(current, other):
                if not r:
                    return True
                if r not in clauses:
                    clauses.add(r)
                    frontier.append(r)
    return False


# All men are mortal. Socrates is a man. Prove: Socrates is mortal.
kb = [
    frozenset({(False, ("Man", "?x")), (True, ("Mortal", "?x"))}),
    frozenset({(True, ("Man", "Socrates"))}),
]
print("Mortal(Socrates) proved:", prove(kb, ("Mortal", "Socrates")))
print("Mortal(Zeus) proved:", prove(kb, ("Mortal", "Zeus")))
