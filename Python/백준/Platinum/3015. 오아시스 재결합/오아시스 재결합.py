import sys

input = sys.stdin.readline

N = int(input())
stack = []
total = 0

for _ in range(N):
    height = int(input())
    count = 1

    while stack and stack[-1][0] < height:
        total += stack.pop()[1]

    if stack and stack[-1][0] == height:
        count += stack[-1][1]
        total += stack.pop()[1]

    if stack:
        total += 1

    stack.append((height, count))

print(total)