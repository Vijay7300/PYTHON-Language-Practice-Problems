class car:           # creating class
    colour="blue"
    brand="BMW"
car1 =car()          # creating object
print(car1.brand)
print(car1.colour)

# constructor
class stu:                # creating class
    def __init__(self):          # default constructor
        pass
    def __init__(self,fullname,college):     # parameterized con.
        self.name=fullname
        self.college=college      # class attributes
        print("name & college")
s1=stu("vijay prajapati","IIT JODHPUR")     # creating obj.
print(s1.name,s1.college)            # obj.  attr.

s2=stu("shiddhart chodhary","IIT JODHPUR")
print(s2.name,s2.college)

# methods
class stu:
    college="IIT jodhpur"        # attr
    def __init__(self,name,marks):
        self.name=name          # attr
        self.marks=marks

    def welcome(self):            # mehtods  or function of class
        print("welcome student")

    def getMarks(self):  # if you do not use con. in the class then class will use con. autometically
        return self.marks
    
s1=stu("vijay ","your marks = 7.5 cgpa")
s1.welcome()
print(s1.getMarks())