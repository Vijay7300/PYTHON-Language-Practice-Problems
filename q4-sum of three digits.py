n=int(input('enter num. ='))
sum=0
while True:
    r=int(n%10)
    n=n/10
    sum +=r
    if n==0:
        break

print('sum = ',sum)