
# armstrong number : abc =(a^3 + b^3 + c^3) and a=a, b=b,  and ab = a^2 + b^2  like this 
#  example    153=1+125+27     , 370,371,407,1634



"""
     1, 2, 3, 4, 5, 6, 7, 8, 9 (single-digit numbers are always Armstrong numbers)
153, 370, 371, 407 (three-digit Armstrong numbers)
1634 (the only four-digit Armstrong number in this range)    """

# Note:Narcissistic Number is a number that is the sum of its own digits each raised to the power of the number of digits same as armstrong  



str=input('enter number: ')
length =len(str)
sum=0
for i in str:
    sum+=int(i)**length

if sum==int(str):
    print('this number is armstrong:')
else:
    print('this number is not armstrong:')

print('sum is: ',sum)