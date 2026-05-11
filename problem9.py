"""
Write a program to print multiplication table of n using for loops in reversed
order.
"""

n = int(input("Enter the number you want multiplication table of: "))
table = 10

for i in range(table):
    print(n*table)
    table-=1