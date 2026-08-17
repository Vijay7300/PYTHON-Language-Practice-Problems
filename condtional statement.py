a,b,c=8,6,7
if(a>=b):
    print("1")
    print("true")
elif(b>=c):
    print("0")
else:
    print("none")


a,b,c=3,5,6.0    #type conversion 
sum=a+b+c         #give automatically float value
print(sum)

"""   give error 
if a,b=2,"3"
sum= a+b    """

# type casting 
a,b=5,"6"   # only calculative value not char in str
c=int(b)
sum=(a+c)
print(sum)

