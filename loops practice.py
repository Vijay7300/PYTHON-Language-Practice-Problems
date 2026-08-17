#uisng while loop
# Q1 print the 1 to 100

i=1
while i<=100:
    print(i)
    i+=1
print("\n")


 # Q2 print the 100 to 1
i=100
while i>=1:
    print(i)
    i-=1
print("\n")


# Q3 print the multiplication table of a number n, 
n=int(input("enter number: "))
i=1
while i<=10:
    print(i*n)
    i+=1
print("\n")


# Q4 print the following list
nums=[1,4,9,16,25,36,49,64,81,100]
idx=0
while idx<len(nums):
    print(nums[idx])
    idx+=1
print("\n")


# Q5 search for a number x given tuple 

t=(1,4,9,16,25,36,49,64,81,100)
x=int(input("entre number: "))

i=0
while i<len(t):
    if(t[i]==x):
        print("element exist at index: ",i)
    else:
        print("element is not exist:")
        break
    i+=1

   