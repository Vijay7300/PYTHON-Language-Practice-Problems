"""   private attr and methods are access only 
      under the class but not access  out of the class   """


class st:
    def __init__(self,marks,att):
        self.__marks=marks     # creating private used double under score
        self.att=att

    def pas(self):
        print(self.__marks)

obj=st(7.5,"90%")
obj.pas()           # class attr is calling in under class by method
print(obj.att)         # class attr is calling  in out of class but it is not private
# print(obj.__marks)     # class attr is calling  in out of class but it is private so give error
print("\n")


class person:
    __name="anonymous"

    def __hello(self):
        print("hello person")

    def welcome(self):
        self.__name

    def gethello(self):
        self.__hello()    # call the hello function

obj1=person()
print(obj1.welcome())   # not access out of the class
print(obj1.gethello())   # access only under the class