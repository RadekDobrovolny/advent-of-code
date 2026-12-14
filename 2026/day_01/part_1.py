counter = dict()

with open('input.txt', 'r') as file:
    for line in file:
        id = int(line)
        counter[id] = counter.get(id, 0) + 1

gizmo_product = 1
for _ in range(3):
    top = max(counter, key=counter.get)
    print(top)
    del counter[top]
    gizmo_product *= top

print(gizmo_product)