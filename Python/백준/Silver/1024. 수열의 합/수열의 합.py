import sys
import math

input = sys.stdin.readline
sys.setrecursionlimit(1000000)

def plus(n):
    if n == 1:
        return 1
    return (n+1) * (n//2) + ((n//2 + 1) if n % 2 == 1 else 0) 

N, L = map(int, input().split())

while True:
    if L > 100:
        print(-1)
        exit()
    x = (N - plus(L-1)) / L
    if int(x) == x and int(x) >= 0:
        for i in range(L):
            print(int(x)+i, end=" ")
        exit()
    L += 1

print(-1)