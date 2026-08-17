# inharitance = when occures one class (child/deived) derives the property and methods of another class(parant/base).
# i) single inharitance

class car:         # parant/base

    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stopped")  

class tatacar(car):       # chied/derived

    def __init__(self,name):
        self.name=name

obj=tatacar("neno")
print(obj.name)
print(obj.start())
print("\n")


# ii) multi-level inharitance

class car: # parant

    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stopped")  

class tata_car(car):  # child

    def __init__(self,name):
        self.name=name

class tata_car_pro(tatacar):  # child of tata_car

    def __init__(self,brand):
        self.brand=brand

obj=tata_car("neno")
print(obj.name)
obj1=tata_car_pro("range rover")
print(obj1.brand)
print(obj1.start())
print("\n")


# iii) multipal inharitance

class A:
    var1="welcome to class to A"

class B:
    var2="welcome to class to B"

class C(A,B):   # multipal
    var3="welcome to class to C"

obj2=C()
print(obj2.var1)
print(obj2.var2)
print(obj2.var3)
