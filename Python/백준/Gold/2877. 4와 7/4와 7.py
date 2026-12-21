import sys
import math

input = sys.stdin.readline
sys.setrecursionlimit(1000000)

K = int(input())

if K == 1:
    print(4)
    exit()
if K == 2:
    print(7)
    exit()
    
    
log2_list = [0, 2, 6, 14, 30, 62, 126, 254, 510, 1022, 2046, 4094, 8190, 16382, 32766, 65534, 131070, 262142, 524286, 1048574, 2097150, 4194302, 8388606, 16777214, 33554430, 67108862, 134217726, 268435454, 536870910, 1073741822, 2147483646, 4294967294, 8589934590, 17179869182]
# n = 0
# cnt = 1
# while n <= 10**9:
#     n = n + 2**cnt
#     log2_list.append(n)
#     cnt += 1

gisu = 0
for i in range(1, len(log2_list)):
    if log2_list[i] >= K:
        gisu = i
        break

# print(K - 2**gisu + 2)
bin_str = bin(K - 2**gisu + 1).replace("0b", "")
# print(bin_str)
if len(bin_str) > gisu:
    bin_str = bin_str[1:]
else:
    bin_str = ((gisu - len(bin_str)) * "0") + bin_str
print(bin_str.replace("0", "4").replace("1", "7"))