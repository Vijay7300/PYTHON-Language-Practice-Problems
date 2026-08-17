# 35.	Print the first 20 numbers of a Fibonacci series

n=int(input('enter number: '))


# def fib(n):
#     if n==2 or n==1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)


# print('fibonacci nth trem  is : ',fib(n))



def fib(n):
    if n==2 or n==1:
        return 1
    else:
       return ( fib(n-1)+fib(n-2))


print('fibonacci series   is : ',fib(n))