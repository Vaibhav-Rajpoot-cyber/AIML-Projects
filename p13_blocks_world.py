class BlocksWorld:
    def __init__(self, supports):
        self.supports = dict(supports)

    def on(self, upper, lower):
        return self.supports.get(upper) == lower

    def on_table(self, block):
        return self.supports.get(block) == "table"

    def clear(self, block):
        return block in self.supports and all(s != block for s in self.supports.values())

    def validate(self):
        blocks = set(self.supports)
        for block, support in self.supports.items():
            if support == block:
                return False, f"{block} cannot be on itself"
            if support != "table" and support not in blocks:
                return False, f"{block} rests on unknown object {support}"
        resting = [s for s in self.supports.values() if s != "table"]
        for support in set(resting):
            if resting.count(support) > 1:
                return False, f"more than one block is placed directly on {support}"
        for block in blocks:
            seen = set()
            current = block
            while current != "table":
                if current in seen:
                    return False, f"circular stacking involving {block}"
                seen.add(current)
                current = self.supports[current]
        return True, "valid state"

    def can_move(self, block, destination):
        if block not in self.supports:
            return False
        if not self.clear(block):
            return False
        if destination == "table":
            return not self.on_table(block)
        if destination == block or destination not in self.supports:
            return False
        return self.clear(destination) and not self.on(block, destination)

    def move(self, block, destination):
        if not self.can_move(block, destination):
            return False
        self.supports[block] = destination
        return True

    def stacks(self):
        result = []
        for block in self.supports:
            if self.on_table(block):
                stack = [block]
                while True:
                    above = [b for b, s in self.supports.items() if s == stack[-1]]
                    if not above:
                        break
                    stack.append(above[0])
                result.append(stack)
        return result

    def describe(self):
        facts = []
        for block, support in sorted(self.supports.items()):
            facts.append(f"on_table({block})" if support == "table" else f"on({block},{support})")
        for block in sorted(self.supports):
            if self.clear(block):
                facts.append(f"clear({block})")
        return ", ".join(facts)


def report(name, supports):
    world = BlocksWorld(supports)
    ok, reason = world.validate()
    print(f"{name}: {world.describe()}")
    print(f"  -> {'VALID' if ok else 'INVALID'}: {reason}")
    return world


if __name__ == "__main__":
    world = report("State 1", {"A": "B", "B": "C", "C": "table", "D": "table"})
    print("  stacks (bottom to top):", world.stacks())
    report("State 2", {"A": "C", "B": "C", "C": "table"})
    report("State 3", {"A": "B", "B": "A"})
    report("State 4", {"A": "A"})
    report("State 5", {"A": "Z"})

    print()
    world = BlocksWorld({"A": "B", "B": "C", "C": "table", "D": "table"})
    for block, destination in [("B", "D"), ("A", "D"), ("B", "table"), ("C", "A"), ("D", "B")]:
        done = world.move(block, destination)
        print(f"move {block} -> {destination}: {'done' if done else 'not allowed'}")
        if done:
            print("  stacks:", world.stacks())

# OUTPUT:
#
# State 1: on(A,B), on(B,C), on_table(C), on_table(D), clear(A), clear(D)
#   -> VALID: valid state
#   stacks (bottom to top): [['C', 'B', 'A'], ['D']]
# State 2: on(A,C), on(B,C), on_table(C), clear(A), clear(B)
#   -> INVALID: more than one block is placed directly on C
# State 3: on(A,B), on(B,A)
#   -> INVALID: circular stacking involving B
# State 4: on(A,A)
#   -> INVALID: A cannot be on itself
# State 5: on(A,Z), clear(A)
#   -> INVALID: A rests on unknown object Z
#
# move B -> D: not allowed
# move A -> D: done
#   stacks: [['C', 'B'], ['D', 'A']]
# move B -> table: done
#   stacks: [['B'], ['C'], ['D', 'A']]
# move C -> A: done
#   stacks: [['B'], ['D', 'A', 'C']]
# move D -> B: not allowed
