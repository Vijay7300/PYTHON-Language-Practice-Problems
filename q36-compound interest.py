'''    The formula is:

         A=p(1+ r/n)^nt -p
 

Where:


A is the amount of money accumulated after t years, including interest.

P is the principal amount (the initial sum of money).

r is the annual interest rate (decimal) in %.

n is the number of times that interest is compounded per year.

t is the time the money is invested or borrowed for, in years.      '''



p=float(input('principal amount: '))
r=float(input('annual rate in %: '))
n=float(input('number of time that interest is compounded per year: '))
t=float(input('the time the money is invested , in years: '))

A =p*((1+r/(100*n))**(n*t)) -p

print('the amount of money accumulated after t years, including interest: ',A)
