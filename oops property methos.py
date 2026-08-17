# we use @property decorator on any method in the class to use method as a property


class st:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math

    @property
    def percentage(self):
        return str((self.phy+self.chem+self.math)/3)+"%"
    
obj=st(86,91,96)
print(obj.percentage)
obj.chem=97   # if change the number
print(obj.percentage)