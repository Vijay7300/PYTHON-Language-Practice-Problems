# classmethod is access only class attr

# in simple way

class prsn:
    name="vijay"     # class attr

    def change_name(self,name):
        prsn.name=name

obj=prsn()
print(obj.name)
obj.change_name("ajay")
print(obj.name)
print("\n")

# by class method

class prsn:
    name="vijay"     # class attr

    def change_name(cls,name):
        cls.name=name

obj=prsn()
print(obj.name)
obj.change_name("ajay")
print(obj.name)
print("\n")

# another class method

class prsn:
    name="vijay"     # class attr

    def change_name(self,name):
        self.__class__.name="ajay"

obj=prsn()
print(obj.name)
obj.change_name("ajay")
print(obj.name)
