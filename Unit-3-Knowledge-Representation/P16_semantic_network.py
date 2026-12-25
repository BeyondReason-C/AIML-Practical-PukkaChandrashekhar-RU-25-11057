# Practical 16: Semantic Network with Forward Chaining

facts = {("canary", "is_a", "bird"), ("bird", "is_a", "animal"),
         ("bird", "has", "wings"), ("animal", "can", "breathe")}


def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for a, r1, b in facts:
            for c, r2, d in facts:
                if r1 == "is_a" and b == c:      # inheritance rule
                    new.add((a, r2, d))
        if new <= facts:
            return facts
        facts |= new


for fact in sorted(forward_chain(facts) - facts):
    print("Inferred:", *fact)
