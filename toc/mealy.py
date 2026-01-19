# Mealy machine transition table
transition = {
    ('S0', '0'): ('S0', 'A'),
    ('S0', '1'): ('S1', 'B'),
    ('S1', '0'): ('S0', 'A'),
    ('S1', '1'): ('S1', 'B')
}

state = 'S0'
output = ""

s = input("Enter binary string: ")

for ch in s:
    if (state, ch) not in transition:
        print("Invalid input symbol detected:", ch)
        break

    state, out = transition[(state, ch)]
    output += out
else:
    print("Final State:", state)
    print("Output string:", output)
