# Note:Narcissistic Number is a number that is the sum of its own digits each raised to the power of the number of digits same as armstrong  



str=input('enter number: ')
length =len(str)
sum=0
for i in str:
    sum+=int(i)**length

if sum==int(str):
    print('this number is Narcissistic:')
else:
    print('this number is not Narcissistic:')

print('sum is: ',sum)