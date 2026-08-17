#  40.	Find the reverse of a number provided by the user(any number of digit)



# n=(input('enter number: '))


# print('reverse of number is: ',n[::-1])



#  other method

n=int(input('enter number: '))

#  something error second method
sum=0
i=0
while n>0 :
    r=n%10
    n=n/10
    t=10**i
    sum=(sum*t)+r
    i=i+1

print('reverse number is: ',sum)
