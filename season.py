month = int(input("Enter a month number (1-12): "))

if month < 1 or month > 12:
    print("Invalid month")
elif month > 2 and month < 6:
    print("Summer")
elif month > 5 and month < 10:
    print("Monsoon")
elif month > 9 and month < 12:
    print("Winter")
else:
    print("Cool Season")
