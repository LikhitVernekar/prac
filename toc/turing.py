def turing_machine():
    # TM for L = { 0^n 1^n }
    TM = {
        # q0: find an unmarked 0
        (0, '0'): ('x', 'R', 1),
        (0, 'x'): ('x', 'R', 0),
        (0, 'y'): ('y', 'R', 3),
        (0, ' '): (' ', 'R', 4),  # accept
        # q1: find matching 1
        (1, '0'): ('0', 'R', 1),
        (1, 'y'): ('y', 'R', 1),
        (1, '1'): ('y', 'L', 2),
        (1, ' '): (' ', 'R', 5),  # reject
        # q2: go back to left
        (2, '0'): ('0', 'L', 2),
        (2, 'x'): ('x', 'L', 2),
        (2, 'y'): ('y', 'L', 2),
        (2, ' '): (' ', 'R', 0),
        # q3: check remaining symbols
        (3, 'y'): ('y', 'R', 3),
        (3, ' '): (' ', 'R', 4)   # accept
    }
    tape = list(input("Enter string: ")) + [' ']
    head = 0
    state = 0
    ACCEPT = 4
    REJECT = 5
    while state not in (ACCEPT, REJECT):
        symbol = tape[head]
        if (state, symbol) not in TM:
            state = REJECT
            break
        write, move, next_state = TM[(state, symbol)]
        tape[head] = write
        state = next_state

        if move == 'R':
            head += 1
        else:
            head -= 1

        if head < 0:
            tape.insert(0, ' ')
            head = 0
        elif head == len(tape):
            tape.append(' ')

    print("ACCEPTED" if state == ACCEPT else "REJECTED")
turing_machine()
