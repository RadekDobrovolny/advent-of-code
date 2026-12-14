colors = "roygbv"

code = ""
with open('input.txt', 'r') as file:
    code = file.readline().strip()

distance = 0
stack = colors
for color in code:
    if len(stack) < len(colors):
        stack += colors
    if color == stack[0]:
        distance += 6
        continue
    d = stack.find(color)
    distance += d
    stack = stack[d:]

print(distance)