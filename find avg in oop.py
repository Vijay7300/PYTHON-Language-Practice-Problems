class st:
    def __init__(self,name ,marks):
        self.name=name
        self.marks=marks

    def getavg(self):
        sum=0
        for val in self.marks:
            sum +=val
        print("hi",self.name,"your average marks is: ",sum/5)

s1=st("vijay prajapati",[7.3,7.4,7.5,7.6,7.7])
s1.getavg()

s1=st("harsh varshney",[8.2,8.3,8.4,8.5,8.6])
s1.getavg()

s1.name="siddharth chodhary"  # we can change your name attr
s1.getavg()

