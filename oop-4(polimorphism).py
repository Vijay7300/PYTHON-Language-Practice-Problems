# polimorphism occur when the same oprator is allowed to have differnt meaning according to the context

"""   oprator and dunder=double under score fuction
            a+b    -->     a.__add__(b)  
            a-b    -->     a.__sub__(b) 
            a*b    -->     a.__mul____(b) 
            a/b    -->     a.__truediv____(b)
            a%b    -->     a.__mod____(b)       """

# which function is already define in python

print(1+2)  # 3
print("vijay "+"prajapati")  # concatenate
print([1,3,8]+[5,6,4])  # merge
print("\n")

# note --> here '+' oprator have three diffrent meanings that is called operator overloding

class complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def showNumber(self):
        print(self.real,"i+", self.img,"j")

    def __add__(self,num1):
        new_real=self.real + num1.real
        new_img=self.img + num1.img
        return complex(new_real,new_img)
    
obj=complex(4,5)
obj.showNumber()

obj1=complex(5,3)
obj1.showNumber()

obj2=obj+obj1
obj2.showNumber()