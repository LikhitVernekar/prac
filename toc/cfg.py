productions = {
    'S': ['aA'],
    'A': ['bB'],
    'B': ['ε']
}
start_symbol = 'S'
terminals = {'a', 'b'}

print("=== CFG to PDA Conversion ===\n")
print("States: {q0, q1}")
print("Start state: q0")
print("Final state: q1")
print("Start stack symbol:", start_symbol)
print("\nTransitions:")
# Push start symbol
print(f"delta(q0, ε, ε) -> (q1, {start_symbol})")
# Variable replacement using productions
for A in productions:
    for rhs in productions[A]:
        print(f"delta(q1, ε, {A}) -> (q1, {rhs})")
# Terminal matching
for t in terminals:
    print(f"delta(q1, {t}, {t}) -> (q1, ε)")
(f"delta(q1, {t}, {t}) -> (q1, eps)")
