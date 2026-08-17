# 22.	Write a program that will tell the number of dogs and chicken are there when the user will provide the value of total heads and legs

d=int(input('enter the no. of dogs: '))
c=int(input('enter the no. of cocks or chickens: '))


legs=4*d +2*c
heads=d+c

print('total legs: ',legs)
print('total heads: ',heads)