# 27.	Write a program to print the first 25 odd numbers

n=int(input('enter number: '))

for i in range(0,n):
    if i%2==0:
        continue
    else:
        print(i)