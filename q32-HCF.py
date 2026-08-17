# 32.	User will provide 2 numbers you have to find the HCF of those 2 numbers


a=int(input('enter first number: '))
b=int(input('enter second number: '))

i=2

while (i<=a and i<=b):
    if(a%i==0 and b%i==0):
        t=i
        i=i+1
    else:
        i=i+1

print('HCF is: ',t)