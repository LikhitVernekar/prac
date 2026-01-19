import itertools

def simplify_grammar(grammar, start):
    # STEP 1: Find nullable variables
    nullable = set()
    changed = True
    while changed:
        changed = False
        for A, prods in grammar.items():
            for p in prods:
                if p == 'e' or all(ch in nullable for ch in p):
                    if A not in nullable:
                        nullable.add(A)
                        changed = True

    # STEP 2: Remove epsilon productions
    new_grammar = {A: set() for A in grammar}

    for A, prods in grammar.items():
        for p in prods:
            if p == 'e':
                continue

            idx = [i for i, ch in enumerate(p) if ch in nullable]
            for r in range(len(idx) + 1):
                for c in itertools.combinations(idx, r):
                    new_p = ''.join(ch for i, ch in enumerate(p) if i not in c)
                    if new_p:
                        new_grammar[A].add(new_p)

    if start in nullable:
        new_grammar[start].add('e')

    grammar = new_grammar

    # STEP 3: Remove unit productions
    changed = True
    while changed:
        changed = False
        for A in grammar:
            for p in list(grammar[A]):
                if len(p) == 1 and p in grammar:
                    grammar[A].remove(p)
                    grammar[A] |= grammar[p]
                    changed = True

    return grammar


# ----------- INPUT ------------
grammar = {
    'S': {'AB', 'a'},
    'A': {'e', 'a'},
    'B': {'e', 'b'}
}
start = 'S'

# ----------- OUTPUT ------------
new_grammar = simplify_grammar(grammar, start)

print("Simplified Grammar:")
for k, v in new_grammar.items():
    print(k, "->", " | ".join(v))
