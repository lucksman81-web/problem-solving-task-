# Write a Python program that takes 3 positive numbers as input:
# InitialValue
# dailyIncrease
# days
# The program should calculate the total over the given number of days.
# Assumptions:
# All three input values are positive numbers.
# days will be a positive integer.
# No need to handle invalid or negative inputs.
# Example:
# Input:
# 5
# 2
# 10

# Output:
# 140

initial_value = int(input())
daily_increase = int(input())
days = int(input())

total = 0 
current = initial_value

for i in range(days):
    total +=current
    current +=daily_increase
print(total)