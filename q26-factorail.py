# 26.	Write a program that can find the factorial of a given number provided by the user


n=int(input('enter number: '))


def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)

print('factorail of ',n,' is : ',fact(n))