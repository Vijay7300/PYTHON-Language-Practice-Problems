'''48.	The natural logarithm can be approximated by the following series.
 
If x is input through the keyboard, write a program to calculate the sum of the first seven terms of this series.  '''



n=int(input('enter data: '))




sum=0
for i in range(2,8): # this range go forward 2 to 7
    sum+=(1/2)*((n-1)/n)**i
    t=(n-1)/n
    

print('sum of the  seris till nth term  is: ',sum+t)
