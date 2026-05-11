"""
Write a program to greet all the person names stored in a list ‘l’ and which starts
with S.
l = ["Ishant","Soham","Akash","Siraj"]

"""
l = ["Ishant","Soham","Akash","Siraj"]

for i in l:
    if i.startswith("S"):
        print(f"Have a Good Day {i}")
