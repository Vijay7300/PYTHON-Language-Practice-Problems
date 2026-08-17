# 54.	Find the index position of a particular character in another string.

str=input('enter data : ')

char=input('enter char: ')

j=-1
for i in str:
    j=j+1
    if char==i:
        print('index of ',char,'is : ',j)