# 25.	Write a program that can multiply 2 numbers provided by the user without using the * operator


a=float(input('enter first number: '))
b=float(input('enter second number: '))

sum=0
i=1
while i<=b:
    sum+=a
    i=i+1

print('product of the numbers: ',sum)