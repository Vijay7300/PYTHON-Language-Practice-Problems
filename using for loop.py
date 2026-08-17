 # using for loop
# Q1  print the following list using for loop

num=[1,4,9,16,25,36,49,64,81,100]

for val in num:
    print(val)


# Q2 search for a number x in the list using for loop
 
n=[1,4,9,16,25,36,49,64,81,100]
x=int(input("enter number: "))
i=0
for val in n:
    if(n[i]==x):
        print("val exist at idx:",i)
    else:
        print("D.N.E.:")
    i+=1   


#Q3  write the elements of up to 100

for ele in range(1,101):
     print(ele)

#Q4  write the elements of 100 to 1
for ele in range(100,0,-1):
     print(ele)

#Q5  write the elements of multiplication table
n=int(input("enter element: "))
for ele in range(1,11):
    print(n*ele)


# Q6 write the sum of n numbers
n=int(input("enter element: "))
i=1
sum=0
while i<=n:
    sum+=i
    i+=1

print(sum)


# Q6 write the sum of n numbers
n=int(input("enter element: "))
i=1
fact=1
while i<=n:
    fact*=i
    i+=1

print("factorial: ",fact)

for i in range(1,45):
    pass   # --> skip the for loop(or abobe part)
print("vijay")