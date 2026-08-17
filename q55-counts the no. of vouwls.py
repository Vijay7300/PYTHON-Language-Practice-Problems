# 55.	Count the number of vowels in a string provided by the user.

str=input('enter data : ')



k=0
for j in str:
    if j=='a' or j=='e' or j=='i' or j=='o' or j=='u':
        k=k+1

print('Total the number of vowels is : ',k)