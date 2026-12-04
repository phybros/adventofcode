all_trees = set()
squares = set()


with open('input.txt', 'r') as f:
    field = f.read().lstrip().rstrip()

    # make a sort of hashmap of the trees
    for y, row in enumerate(field.split("\n")):
        for x, col in enumerate(row):
            if col == '#':
                all_trees.add((float(x), float(y)))

    all_distances = {}
    for tree in all_trees:
        # print(f"tree {tree}")
        distances = {}
        for ot in all_trees:
            if tree == ot:
                continue
            # print(f"  ot {ot}")

            center = ((tree[0] + ot[0])/2, (tree[1] + ot[1])/2)
            halfdiag = ((tree[0] - ot[0])/2, (tree[1] - ot[1])/2)

            # print(f"    center {center} half {halfdiag}")

            third = (center[0] - halfdiag[1], center[1] + halfdiag[0])
            fourth = (center[0] + halfdiag[1], center[1] - halfdiag[0])

            # print(f"    third {third} fourth {fourth}")

            if (third in all_trees) and (fourth in all_trees):
                # print("      trees present!")

                p = (tree, ot, third, fourth)
                square = tuple(sorted(p, key=lambda x: (x[0], x[1])))

                if square not in squares:
                    squares.add(square)

    print(len(squares))
