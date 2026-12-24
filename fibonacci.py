# Fibonacci Sequence for n = 6, 
# If n =0 , print 0, n = 1, print 1. Assume n >= 0
# Input:
# 6
# Output:
# 1 1 2 3 5 8

# Input:
# 0
# Output:
# 0

n = int(input())
a = 0
b = 1
for i in range (1,n+1):
    print(a)
    c = a+b
    a = b
    b = c