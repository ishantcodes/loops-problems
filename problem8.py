"""

Write a program to print the following star pattern.
* * *
*   * for n = 3
* * *

"""

n = int(input("enter the no. of rows: "))

for i in range(n):
    if i==0 or i==n-1:
        print(" * " * n)
    else:
        print(" * "+"   "*(n-2)+" * ")