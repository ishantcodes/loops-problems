#Write a program to find the sum of first n natural numbers using while loop.

n = int(input("Enter the number up to which you want to add natural numbers: "))

i = 1
sum=0
while i<=n:
   sum = sum+i
   i+=1
   
print(sum)
