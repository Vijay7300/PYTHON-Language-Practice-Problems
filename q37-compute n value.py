# 37.	Write a Python program that accepts an integer (n) and computes the value of n+nn+nnn.



n=int(input('enter number: '))


i=1
sum=0
while i<=3:
    sum+=n**i
    i=i+1

print('value is: ',sum)