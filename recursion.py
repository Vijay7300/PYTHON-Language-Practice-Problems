# print the all elements from n to 1 bky rec.
def show(n):
    if(n==0):
        return 
    else:
        print(n)
    return   show(n-1)
show(5)
print("\n")

# find the factorial  by rec.
def fact(n):
    if(n==0 or n==1):
        return 1
    else:
      return  n*fact(n-1)
print("factorial: ",fact(6))
print("\n")

# Q1 find the sum of n number by rec.
def sum(n):
    if(n==1):
        return 1
    else:
        return sum(n-1)+n
print("sum: ",sum(500))
print("\n")

# Q3 write a recursive function to print all elements in a list . hint: (use list & index as parameter)

def printele(list,idx=0):
    if(idx==len(list)):
        return 
    print(list[idx])
    printele(list,idx+1)
name =["vijay","ajay","teekam","sanjay","bhanu","vivek"]
printele(name)