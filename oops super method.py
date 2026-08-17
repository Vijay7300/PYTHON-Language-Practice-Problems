# super() method is used to access the method of parant class

class car:
    def __init__(self,type):
        self.type=type

    @staticmethod
    def start():
        print("car started")
    
    @staticmethod
    def model():
        print("range rover")

class tata_car(car):
    def __init__(self, type):
        super().__init__(type)     # call the type function
        super().start()          # call the start function
        super().model()          # call the model function

obj=tata_car("electic")
print(obj.type)
