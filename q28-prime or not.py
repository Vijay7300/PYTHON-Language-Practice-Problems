# 28.	Write a program to print whether a given number is prime number or not


n=int(input('enter number: '))

i=2
while i<=n:
    if n%i==0:
        i=i+1

        
    else:
        print('this number is  not prime: ')
        break
    