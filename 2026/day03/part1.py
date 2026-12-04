all_trees = {}
trees_by_row = {}
trees_by_col = {}
squares = []

with open('input.txt', 'r') as f:
    field = f.read().lstrip().rstrip()

    # make a sort of hashmap of the trees
    for y, row in enumerate(field.split("\n")):
        for x, col in enumerate(row):
            if col == '#':
                all_trees[(x, y)] = True

                if y not in trees_by_row:
                    trees_by_row[y] = []
                if x not in trees_by_col:
                    trees_by_col[x] = []

                trees_by_row[y].append((x, y))
                trees_by_col[x].append((x, y))



    for tree in all_trees:
        # if not (tree[0] == 1 and tree[1] == 1):
        #     continue
        corners = []

        trees_on_this_col = trees_by_col[tree[0]]
        trees_on_this_row = trees_by_row[tree[1]]

        # print(f"tree: {tree}")

        for x, xt in enumerate(trees_on_this_row):
            if xt == tree:
                continue

            # print(f"  checking tree {xt}")
            side_length = xt[0] - tree[0]
            # print(f"    side: {side_length}")

            potential = (xt[0], side_length + xt[1])
            # print(f"    potential {potential}")

            if potential in all_trees:
                # print(f"      potential found {potential}")

                trees_on_potential_row = trees_by_row[potential[1]]
                final = (tree[0], potential[1])

                if final in all_trees:
                    p = (tree, xt, potential, final)
                    square = tuple(sorted(p, key=lambda x: (x[0], x[1])))

                    if square not in squares:
                        squares.append(square)

    print(f"{len(squares)}")
