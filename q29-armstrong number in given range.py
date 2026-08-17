# 29.	Print all the armstrong numbers in the range of 100 to 1000


for i in range(100,1000):
        r=i%10
        t=(i//10)%10
        h=i//100
        sum=r**3 + t**3 +h**3
        if sum==i:
            print('this number ', i ,' is armstrong:')
    
    