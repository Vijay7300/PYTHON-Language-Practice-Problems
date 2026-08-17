# Q1 stored this in dict.
dict={ "table":["a piece of furniture",",list of factor & figure"],
      "cat": "a small animal"
      }
print(dict)

#Q2 find the total no. of classrooms of the given data
givenlist={"python","java","c++","python","javascript","java","python","java","c++","c"}
print(type(givenlist))
print(givenlist)
print(len(givenlist))


# Q3 take input three sub and their marks and stored in a dict. 
marks={}

x=int(input("enter phy: "))
marks.update({"phy: ":x})

x=int(input("enter chem: "))
marks.update({"chem: ":x})

x=int(input("enter math: "))
marks.update({"math: ":x})

print(marks)


#Q4 stored value as seprate  9,9.0

# set={9,9.0} --> print only 9
# set={ 9,"9.0"}  or set={ "9",9.0} --> this is write way both print
# one another method
set={
     ("int",9),
    ("flaot",9.0)
}
print(set)