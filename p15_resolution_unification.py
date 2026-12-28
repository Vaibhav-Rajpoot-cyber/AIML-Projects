def is_var(t):
    return isinstance(t, str) and t.startswith("?")


def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t


def occurs(v, t, s):
    t = walk(t, s)
    if t == v:
        return True
    if isinstance(t, tuple):
        return any(occurs(v, a, s) for a in t[1:])
    return False


def unify(a, b, s):
    if s is None:
        return None
    a, b = walk(a, s), walk(b, s)
    if a == b:
        return s
    if is_var(a):
        return None if occurs(a, b, s) else {**s, a: b}
    if is_var(b):
        return unify(b, a, s)
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and len(a) == len(b):
        for x, y in zip(a[1:], b[1:]):
            s = unify(x, y, s)
            if s is None:
                return None
        return s
    return None


def subst(t, s):
    t = walk(t, s)
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(x, s) for x in t[1:])
    return t


def term_str(t):
    if isinstance(t, tuple):
        return t[0] + "(" + ",".join(term_str(x) for x in t[1:]) + ")"
    return t


def lit_str(lit):
    sign, pred, args = lit
    return ("" if sign else "~") + pred + "(" + ",".join(term_str(a) for a in args) + ")"


def clause_str(clause):
    if not clause:
        return "[] (empty clause)"
    return " | ".join(sorted(lit_str(l) for l in clause))


def rename_term(t, tag):
    if is_var(t):
        return t + tag
    if isinstance(t, tuple):
        return (t[0],) + tuple(rename_term(x, tag) for x in t[1:])
    return t


def rename(clause, tag):
    return frozenset((s, p, tuple(rename_term(a, tag) for a in args)) for s, p, args in clause)


def canon(clause):
    mapping = {}

    def r(t):
        if is_var(t):
            if t not in mapping:
                mapping[t] = "?v" + str(len(mapping))
            return mapping[t]
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(x) for x in t[1:])
        return t

    ordered = sorted(clause, key=lit_str)
    return frozenset((s, p, tuple(r(a) for a in args)) for s, p, args in ordered)


def resolvents(c1, c2):
    found = []
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1[2]) == len(l2[2]):
                s = {}
                for a, b in zip(l1[2], l2[2]):
                    s = unify(a, b, s)
                    if s is None:
                        break
                if s is None:
                    continue
                merged = (c1 - {l1}) | (c2 - {l2})
                new = frozenset((sg, p, tuple(subst(a, s) for a in args)) for sg, p, args in merged)
                found.append((new, s))
    return found


def is_tautology(clause):
    return any((not sign, pred, args) in clause for sign, pred, args in clause)


def prove(kb, negated_goal, limit=500):
    clauses = []
    origin = {}
    for c in kb + negated_goal:
        c = canon(c)
        if c not in origin:
            origin[c] = ("given", None, None, None)
            clauses.append(c)
    j = 0
    while j < len(clauses) and len(clauses) < limit:
        for i in range(j):
            for new, s in resolvents(clauses[i], rename(clauses[j], "_r")):
                new = canon(new)
                if is_tautology(new) or new in origin:
                    continue
                origin[new] = ("resolved", clauses[i], clauses[j], s)
                clauses.append(new)
                if not new:
                    return True, clauses, origin
        j += 1
    return False, clauses, origin


def print_proof(clauses, origin):
    empty = frozenset()
    needed = []

    def collect(c):
        if c in needed:
            return
        kind, p1, p2, _ = origin[c]
        if kind == "resolved":
            collect(p1)
            collect(p2)
        needed.append(c)

    collect(empty)
    ids = {c: n + 1 for n, c in enumerate(needed)}
    for c in needed:
        kind, p1, p2, s = origin[c]
        if kind == "given":
            print(f"  {ids[c]}. {clause_str(c)}   [given]")
        else:
            sub = ", ".join(f"{k}/{term_str(subst(k, s))}" for k in sorted(s))
            print(f"  {ids[c]}. {clause_str(c)}   [resolve {ids[p1]} and {ids[p2]}; unifier {{{sub}}}]")


def run(title, kb, negated_goal):
    print(title)
    proved, clauses, origin = prove(kb, negated_goal)
    if proved:
        print_proof(clauses, origin)
        print("  Empty clause derived, so the theorem is proved\n")
    else:
        print("  No contradiction found, theorem not proved\n")


if __name__ == "__main__":
    print("Unification examples")
    print(" ", unify(("f", "?x", "b"), ("f", "a", "?y"), {}))
    print(" ", unify(("f", "?x"), ("g", "?x"), {}))
    print(" ", unify("?x", ("f", "?x"), {}))
    print()

    socrates_kb = [
        frozenset({(False, "Human", ("?x",)), (True, "Mortal", ("?x",))}),
        frozenset({(True, "Human", ("Socrates",))}),
    ]
    socrates_goal = [frozenset({(False, "Mortal", ("Socrates",))})]
    run("Theorem 1: Human(x) -> Mortal(x), Human(Socrates) therefore Mortal(Socrates)", socrates_kb, socrates_goal)

    chain_kb = [
        frozenset({(False, "P", ("?x",)), (True, "Q", ("?x",))}),
        frozenset({(False, "Q", ("?x",)), (True, "R", ("?x",))}),
        frozenset({(False, "R", ("?x",)), (True, "S", ("?x",))}),
        frozenset({(True, "P", ("a",))}),
    ]
    chain_goal = [frozenset({(False, "S", ("a",))})]
    run("Theorem 2: P->Q, Q->R, R->S, P(a) therefore S(a)", chain_kb, chain_goal)

    func_kb = [
        frozenset({(False, "Parent", ("?x", "?y")), (True, "Ancestor", ("?x", "?y"))}),
        frozenset({(False, "Parent", ("?x", "?y")), (False, "Ancestor", ("?y", "?z")), (True, "Ancestor", ("?x", "?z"))}),
        frozenset({(True, "Parent", ("ram", "shyam"))}),
        frozenset({(True, "Parent", ("shyam", "gita"))}),
    ]
    func_goal = [frozenset({(False, "Ancestor", ("ram", "gita"))})]
    run("Theorem 3: Parent and Ancestor rules therefore Ancestor(ram, gita)", func_kb, func_goal)

    bad_goal = [frozenset({(False, "Mortal", ("Zeus",))})]
    run("Theorem 4: Mortal(Zeus) from the Socrates knowledge base", socrates_kb, bad_goal)

# OUTPUT:
#
# Unification examples
#   {'?x': 'a', '?y': 'b'}
#   None
#   None
#
# Theorem 1: Human(x) -> Mortal(x), Human(Socrates) therefore Mortal(Socrates)
#   1. ~Mortal(Socrates)   [given]
#   2. Mortal(?v0) | ~Human(?v0)   [given]
#   3. Human(Socrates)   [given]
#   4. Mortal(Socrates)   [resolve 2 and 3; unifier {?v0/Socrates}]
#   5. [] (empty clause)   [resolve 1 and 4; unifier {}]
#   Empty clause derived, so the theorem is proved
#
# Theorem 2: P->Q, Q->R, R->S, P(a) therefore S(a)
#   1. S(?v0) | ~R(?v0)   [given]
#   2. ~S(a)   [given]
#   3. ~R(a)   [resolve 1 and 2; unifier {?v0/a}]
#   4. P(a)   [given]
#   5. Q(?v0) | ~P(?v0)   [given]
#   6. R(?v0) | ~Q(?v0)   [given]
#   7. R(?v0) | ~P(?v0)   [resolve 5 and 6; unifier {?v0/?v0_r}]
#   8. R(a)   [resolve 4 and 7; unifier {?v0_r/a}]
#   9. [] (empty clause)   [resolve 3 and 8; unifier {}]
#   Empty clause derived, so the theorem is proved
#
# Theorem 3: Parent and Ancestor rules therefore Ancestor(ram, gita)
#   1. Ancestor(?v0,?v1) | ~Parent(?v0,?v1)   [given]
#   2. Parent(shyam,gita)   [given]
#   3. Ancestor(shyam,gita)   [resolve 1 and 2; unifier {?v0/shyam, ?v1/gita}]
#   4. ~Ancestor(ram,gita)   [given]
#   5. Ancestor(?v0,?v1) | ~Ancestor(?v2,?v1) | ~Parent(?v0,?v2)   [given]
#   6. Parent(ram,shyam)   [given]
#   7. Ancestor(ram,?v0) | ~Ancestor(shyam,?v0)   [resolve 5 and 6; unifier {?v0/ram, ?v2/shyam}]
#   8. ~Ancestor(shyam,gita)   [resolve 4 and 7; unifier {?v0_r/gita}]
#   9. [] (empty clause)   [resolve 3 and 8; unifier {}]
#   Empty clause derived, so the theorem is proved
#
# Theorem 4: Mortal(Zeus) from the Socrates knowledge base
#   No contradiction found, theorem not proved
