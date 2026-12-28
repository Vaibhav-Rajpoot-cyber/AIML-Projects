class SemanticNetwork:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add(self, subject, relation, obj):
        self.facts.add((subject, relation, obj))

    def add_rule(self, premises, conclusion):
        self.rules.append((premises, conclusion))

    @staticmethod
    def is_var(term):
        return term.startswith("?")

    def match(self, pattern, fact, binding):
        binding = dict(binding)
        for p, f in zip(pattern, fact):
            if self.is_var(p):
                if p in binding and binding[p] != f:
                    return None
                binding[p] = f
            elif p != f:
                return None
        return binding

    def solve(self, premises, binding):
        if not premises:
            yield binding
            return
        first, rest = premises[0], premises[1:]
        for fact in list(self.facts):
            b = self.match(first, fact, binding)
            if b is not None:
                yield from self.solve(rest, b)

    def instantiate(self, pattern, binding):
        return tuple(binding.get(t, t) for t in pattern)

    def forward_chain(self):
        derived = []
        changed = True
        while changed:
            changed = False
            for premises, conclusion in self.rules:
                for binding in list(self.solve(premises, {})):
                    new_fact = self.instantiate(conclusion, binding)
                    if new_fact not in self.facts:
                        self.facts.add(new_fact)
                        derived.append((new_fact, premises, binding))
                        changed = True
        return derived

    def query(self, subject=None, relation=None, obj=None):
        return sorted(
            f for f in self.facts
            if (subject is None or f[0] == subject)
            and (relation is None or f[1] == relation)
            and (obj is None or f[2] == obj)
        )


if __name__ == "__main__":
    net = SemanticNetwork()
    for s, r, o in [
        ("Tweety", "is_a", "Canary"),
        ("Canary", "is_a", "Bird"),
        ("Bird", "is_a", "Animal"),
        ("Bird", "has", "Wings"),
        ("Bird", "can", "Fly"),
        ("Canary", "has_colour", "Yellow"),
        ("Animal", "can", "Breathe"),
        ("Rex", "is_a", "Dog"),
        ("Dog", "is_a", "Mammal"),
        ("Mammal", "is_a", "Animal"),
        ("Mammal", "has", "Fur"),
        ("Dog", "can", "Bark"),
    ]:
        net.add(s, r, o)

    net.add_rule([("?x", "is_a", "?y"), ("?y", "is_a", "?z")], ("?x", "is_a", "?z"))
    net.add_rule([("?x", "is_a", "?y"), ("?y", "has", "?p")], ("?x", "has", "?p"))
    net.add_rule([("?x", "is_a", "?y"), ("?y", "can", "?a")], ("?x", "can", "?a"))

    print(f"Initial facts: {len(net.facts)}")
    derived = net.forward_chain()
    print(f"New facts inferred by forward chaining: {len(derived)}")
    for fact, _, _ in derived:
        print("  ", fact)

    print()
    print("Everything known about Tweety:")
    for fact in net.query(subject="Tweety"):
        print("  ", fact)
    print("Everything known about Rex:")
    for fact in net.query(subject="Rex"):
        print("  ", fact)
    print("Can Rex breathe?", ("Rex", "can", "Breathe") in net.facts)
    print("Can Rex fly?", ("Rex", "can", "Fly") in net.facts)

# OUTPUT:
#
# Initial facts: 12
# New facts inferred by forward chaining: 19
#    ('Canary', 'is_a', 'Animal')
#    ('Rex', 'is_a', 'Mammal')
#    ('Dog', 'is_a', 'Animal')
#    ('Tweety', 'is_a', 'Bird')
#    ('Tweety', 'has', 'Wings')
#    ('Rex', 'has', 'Fur')
#    ('Canary', 'has', 'Wings')
#    ('Dog', 'has', 'Fur')
#    ('Tweety', 'can', 'Fly')
#    ('Rex', 'can', 'Bark')
#    ('Dog', 'can', 'Breathe')
#    ('Canary', 'can', 'Fly')
#    ('Canary', 'can', 'Breathe')
#    ('Bird', 'can', 'Breathe')
#    ('Mammal', 'can', 'Breathe')
#    ('Tweety', 'is_a', 'Animal')
#    ('Rex', 'is_a', 'Animal')
#    ('Tweety', 'can', 'Breathe')
#    ('Rex', 'can', 'Breathe')
#
# Everything known about Tweety:
#    ('Tweety', 'can', 'Breathe')
#    ('Tweety', 'can', 'Fly')
#    ('Tweety', 'has', 'Wings')
#    ('Tweety', 'is_a', 'Animal')
#    ('Tweety', 'is_a', 'Bird')
#    ('Tweety', 'is_a', 'Canary')
# Everything known about Rex:
#    ('Rex', 'can', 'Bark')
#    ('Rex', 'can', 'Breathe')
#    ('Rex', 'has', 'Fur')
#    ('Rex', 'is_a', 'Animal')
#    ('Rex', 'is_a', 'Dog')
#    ('Rex', 'is_a', 'Mammal')
# Can Rex breathe? True
# Can Rex fly? False
