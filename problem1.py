"""
Write a program to print multiplication table of a given number using for loop.
"""

num = int(input("    Enter the number you want the multiplication table of: "))
i=1
while(1<=i<11):
    print(num*i)
    i+=1


#OR


n = int(input(':  '))

for i in range(n, (n*10)+1, n):
    print(i)