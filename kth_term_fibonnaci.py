# Print the n terms after the kth term of a Fibonacci Sequence. 

# Sample Input
# N = 7
# K = 3

# Output
# 3
# 5
# 8
# 13

n = int(input())
k = int(input())

a = 0
b = 1

for i in range(n + 1):
    if i > k:
        print(a)
    c = a + b
    a = b
    b = c
