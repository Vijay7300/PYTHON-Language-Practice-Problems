# 33.	User will provide 2 numbers you have to find the by LCM of those 2 numbers

a=int(input('enter first number: '))
b=int(input('enter second number: '))

i=2
sum=1
t=1
while (i<=a and i<=b):
    if(a%i==0 and b%i==0):
        t=i
        sum*=i
        i=i+1
    else:
        i=i+1

print('LCM is: ',sum*(a/t)*(b/t))