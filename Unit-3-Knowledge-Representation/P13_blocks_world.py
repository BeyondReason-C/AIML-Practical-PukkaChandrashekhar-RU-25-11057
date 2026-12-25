# Practical 13: Blocks World

def is_valid(on):
    """on maps each block to the block below it, or "table"."""
    supports = [s for s in on.values() if s != "table"]
    if len(supports) != len(set(supports)):
        return False                      # two blocks on the same block
    for block in on:
        seen, current = set(), block
        while current != "table":
            if current in seen or current not in on:
                return False              # cycle or missing block
            seen.add(current)
            current = on[current]
    return True


def clear(block, on):
    return block not in on.values()


states = {
    "Stack A-B-C": {"A": "B", "B": "C", "C": "table"},
    "A and B both on C": {"A": "C", "B": "C", "C": "table"},
    "A on B, B on A": {"A": "B", "B": "A"},
}
for name, state in states.items():
    valid = is_valid(state)
    print(f"{name}: {'valid' if valid else 'invalid'}")
    if valid:
        print("  clear:", [b for b in state if clear(b, state)])
        print("  on table:", [b for b in state if state[b] == "table"])
