'''  47.	Write a Python Program to Find the Sum of the Series till the nth term:
1 + x^2/2 + x^3/3 + … x^n/n
n will be provided by the user   '''

n=int(input('enter data: '))




sum=0
x=5
for i in range(1,n+1): # this range go forward 1 to (n+1)-1
      sum+=(x**i)/i

print('sum of the  seris till nth term  is: ',sum)

      