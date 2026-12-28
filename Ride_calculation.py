t = input()
k = int(input())

if t == 'P':
    fare = k * 30
elif t == 'L':
    fare = k * 20
elif t == 'O':
    fare = k * 15
else:
    fare = 0

tax = fare * 10 // 100
c = fare + tax

print(c)
