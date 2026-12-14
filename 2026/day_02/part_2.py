COLORS = "roygbv"

code = ""
with open('input.txt', 'r') as file:
    code = file.readline().strip()

counter = dict()
for color in code:
    counter[color] = counter.get(color, 0) + 1

total_dist = 0
pos = "r"
for _ in range(len(counter)):

    longest_dist = 0
    for color in counter.keys():
        dist = (COLORS.find(color) - COLORS.find(pos)) % 6 or 6
        if dist > longest_dist:
            longest_dist = dist
            next_color = color

    pos = next_color
    total_dist += longest_dist + (counter.pop(pos) - 1) * 6

print(total_dist)