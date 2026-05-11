"""
Write a program to print the following star pattern.
  *
 ***
***** for n = 3
"""
n = int(input("enter the no. of rows: "))

for i in range(n):
    space = " " * (n-i-1)
    stars = "*" * (2*i+1)
    print(space+stars)