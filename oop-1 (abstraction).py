class car:
    def __init__(self):
        self.acc=False
        self.brk=False      # abstraction means that hide the unnecessary details
        self.clutch=False

    def start(self):
        self.acc=True
        self.clutch=True
        print("car started")

obj=car()
obj.start()
print(obj.acc) 
print("\n")

#  delete the attributes of the class use the del-keyword
del obj.acc
del obj.clutch
print(obj.acc)    # not access acc