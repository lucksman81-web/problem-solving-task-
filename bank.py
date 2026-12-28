balance = int(input(""))
withdrawal = int(input(""))

if withdrawal <= balance:
    remaining = balance - withdrawal
    print(remaining)
else:
    print("Insufficient Balance")
