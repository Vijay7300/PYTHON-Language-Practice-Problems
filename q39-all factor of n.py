#    39.	Print all factors of a given number provided by the user



n=int(input('enter number: '))

i=2
while n>=i:
    if n%i==0:
        print('factors: ',i)
        i+=1
    else:
        i+=1