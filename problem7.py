"""
Write a program to print the following star pattern:
*
**
*** for n = 3
"""

n = int(input("enter the mo. of rows: "))

for i in range(n):
    stars = "*"*(i+1)
    print(stars)