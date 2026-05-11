#Write a program to find whether a given number is prime or not.

num = int(input("Enter your number: "))

for i in range(2,num):
    if num%i == 0:
        print("not a prime number")
        break
else:
    print("prime number")
    