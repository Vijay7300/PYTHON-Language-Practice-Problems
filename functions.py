def sum(a,b):    # fuction definition
    sum=a+b
    return sum
print(sum(4,1))   # function call
print(sum(4,6))
print(sum(4,11))
print(type(sum))

# default paramerter
def prod(a,b=6):      # if def prod(a=5,b)  -->  give error
    prod=a*b
    print(prod)
    return prod
prod(5)

# practice question 
# Q1 print the length of the list (list as the parameter)

cities=["jaipur","dilhi","mumbai","kolkata"]
list=[1,25.1,5,3,4]

def print_len(ani_variable):
    print(len(ani_variable))
print_len(cities)
print_len(list)
print("\n")

# Q2 print  the list of a single line  (list as the parameter)

cities=["jaipur","dilhi","mumbai","kolkata"]
list=[1,25.1,5,3,4]

def print_len(li):
   for i in li:
      print(i, end=" ")
print_len(list)
print("\n")
print_len(cities)
print("\n")

# Q3 find the factorial of n (n is the parameter)
def fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
        print(fact)                    #  --> factorial all values up to x
    print("factorial:", fact)             # --> factorial oniy x
x=int(input("enter number: "))
fact(x)
print("\n")


# Q4 Convert the value of USD to INR

def convert(val):
    inr=val*83
    print(val,"USD = ",inr, "INR")
convert(8)

# Q5 WAP to user input a number then check if it is a odd or even 

n=int(input("enter number: "))
def check(val):
    if(val%2==0):
        print("number is even:")
    else:
        print("number is odd:")
check(n)