transition = {
    ('q0', '0'): 'q0',
    ('q0', '1'): 'q1',
    ('q1', '0'): 'q0',
    ('q1', '1'): 'q1'
}
# Output depends ONLY on state (Moore property)
output = {
    'q0': 'A',
    'q1': 'B'
}
state = 'q0'
result = output[state]   # output of start state
s = input("Enter binary string: ")
for ch in s:
    state = transition[(state, ch)]
    result += output[state]
print("Output string:", result)
