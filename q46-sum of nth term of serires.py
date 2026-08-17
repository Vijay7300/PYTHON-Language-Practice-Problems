'''  46.	Write a program to calculate the sum of the following series till the nth term
1/1! + 2/2! + 3/3! + 4/4! +…….+ n/n!
n will be provided by the user           '''


n=int(input('enter data: '))




sum=0
for i in range(1,n+1): # this range go forward 1 to (n+1)-1

    def fact(i):
        if i==1 or i==0:
           return 1
        else:
           return i*fact(i-1)

    sum+=i/fact(i)

print('sum of nth term of seris is: ',sum)