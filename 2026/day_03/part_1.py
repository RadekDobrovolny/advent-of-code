wood = []

with open('input.txt', 'r') as file:
    for line in file:
        wood.append(line.strip())


squares = 0
for x, row in enumerate(wood):
    trees = [i for i, tree in enumerate(row) if tree == "#"]

    for i, tree in enumerate(trees):
        for second_tree in trees[i + 1:]:
            d = second_tree - tree

            if x+d >= len(row):
                break

            if wood[x+d][tree] == "#" and wood[x+d][second_tree] == "#":
                squares += 1

print(squares)
