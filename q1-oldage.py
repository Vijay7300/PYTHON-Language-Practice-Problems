x=int(input("age-i ="))
y=int(input("age-ii ="))
z=int(input("age-iii ="))

if(x>y and x>z):
    print("age-i is oldest person:")

elif(x<y and y>z):
    print("age-ii is oldest person:")

else:
    print("age-iii is oldest person:")