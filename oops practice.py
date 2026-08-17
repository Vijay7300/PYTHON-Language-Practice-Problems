# Q1
class circle:
    def __init__(self,radius):
        self.radius=radius

    
    def area(self):
        pi=3.14
        return print(pi*self.radius*self.radius)
    
    
    def parameter(self):
        pi=3.14
        return print(2*pi*self.radius)
    
obj=circle(5)
obj.area()
obj.parameter()
print("\n")

# Q2
class employee:
    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary

    def show_details(self):
        print("your role is =",self.role)
        print("your department is =",self.dept)
        print("your salary is =",self.salary)

class Engineer(employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("data scientist","finence",300000)

obj1=Engineer("vijay prajapti",22)
obj1.show_details()
print("\n")


#Q3
class order:
    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,ord2):
        return self.price > ord2.price

ord1=order("lays chips",20)
ord2=order("cold cophy",80)

print(ord1 < ord2)