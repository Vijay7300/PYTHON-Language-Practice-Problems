'''  Write a program that keeps on accepting a number from the user until the user enters Zero. 
Display the sum and average of all the numbers   '''


# something error

while True:
    if n>0:
        n=int(input('enter data: '))
    else:
        break


i=0
sum=0
while n>0:
    i=i+1
    sum+=n
    avg=sum/i

    
    

print('sum of the  seris till nth term  is: ',sum)
print('average of the  seris till nth term  is: ',avg)