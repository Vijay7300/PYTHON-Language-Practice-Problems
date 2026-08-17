''' 53.	Count the frequency of a particular character in a provided string.
 Eg 'hello how are you' is the string, the frequency of h in this string is 2.  '''


str=input('enter data: ')

char=input('enter char: ')

j=0
for i in str:
    if char==i:
        j=j+1
    

print('frequency of this char ',char,'is :',j)