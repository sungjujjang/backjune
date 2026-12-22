import sys
import math

input = sys.stdin.readline
sys.setrecursionlimit(1000000)

S = str(input()).strip()

if S[0] == "0":
    print(0)
    exit()

if len(S) == 1:
    print(1)
    exit()

dp = [0] * (len(S)+1)
dp[0] = 1
dp[1] = 1

for i in range(2, len(S)+1):
    if S[i-1] == "0":
        if S[i-2] == "0":
            print(0)
            exit()
        if int(S[i-2]+S[i-1]) > 26:
            print(0)
            exit()
        dp[i] = dp[i-2]
        continue
    dp[i] = dp[i-1] + dp[i-2] if 10 <= int(S[i-2]+S[i-1]) <= 26 else dp[i-1]
    dp[i] %= 1000000

print(dp[len(S)])
