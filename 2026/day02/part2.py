order = 'roygbv'
sort_order = 'rvbgyo'

def get_distance(f, t):
    fi = order.index(f)
    ti = order.index(t)

    if fi == ti:
        return len(order)

    if ti > fi:
        return ti - fi

# v to b should be 5
# v = 5, b = 4
# v to r should be 1
    if fi > ti:
        return len(order) - (fi - ti)

    return 0

# handle repeats (add len(order))
# handle 0 distances
with open('input.txt', 'r') as f:
    program = f.read().lstrip().rstrip()
    rearranged = sorted(program, key=lambda x: sort_order.index(x))

    total = 0;
    last_instruction = rearranged[0]
    for instruction in rearranged:
        d = get_distance(last_instruction, instruction)
        total += d

        last_instruction = instruction

    print(total)
