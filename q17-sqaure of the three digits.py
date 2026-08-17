# n=int(input('enter number: '))


# if (100<=n<=999):
#       h=n//100
#       t=(n//10)%10
#       r=n%10
#       sum=h*h+t*t+r*r
# else:
#       print('this is not three digit number:')

# print('sum of 3 digits number: ',sum)



# other method

str=input('enter number: ')

sum=0
for i in str:
    sum+=int(i)**2

print(sum)