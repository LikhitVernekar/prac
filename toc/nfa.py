states = ['q0', 'q1']
alphabet = ['0', '1']
start = 'q0'
finals = ['q1']
trans = {
    ('q0', '0'): ['q0', 'q1'],
    ('q0', '1'): ['q0'],
    ('q1', '1'): ['q1']
}
# DFA construction
dfa = [ {start} ]
dfa_trans = {}
for s in dfa:
    for a in alphabet:
        next_set = set()
        for q in s:
            if (q, a) in trans:
                next_set.update(trans[(q, a)])
        if next_set:
            if next_set not in dfa:
                dfa.append(next_set)
            dfa_trans[(tuple(s), a)] = tuple(next_set)
# Output
print("DFA States:")
for s in dfa:
    print(s, "(Final)" if any(q in finals for q in s) else "")
print("\nDFA Transitions:")
for (s, a), t in dfa_trans.items():
    print(s, "--", a, "-->", t)
