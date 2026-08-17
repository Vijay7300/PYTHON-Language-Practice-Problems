dict={                   # nested dictionary
    "name":"vijay",
    "cgpa":7.5,
    "marks":[7,8,9],
    "score":{
        "chem":91,
        "math":95,
        "phy":86
    }
}
print(dict)
print(type(dict))
print(dict["name"])
print(dict["score"]["math"])

#dictionay methods
print(dict.keys())
print(dict.values())
print(dict.items())
print(dict.get("marks"))
dict.update(dict={"age":22})
print(dict)
print(dict.get("marks1"))



nulldict={}      #to assign or add new
nulldict["name"]="vijay"
print(nulldict)