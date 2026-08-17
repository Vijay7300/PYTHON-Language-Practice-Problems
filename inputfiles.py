list=[45,40,35.5,23]

print(list)
print(len(list))
print(list[0])
print(list[1:3])
print(list[-4:-1])

print(list.append(45))  # add one element at the end
print(list.sort())
print(list)
print("\n")

list1=[45,42,35.5,22]
print(list1.reverse())
print(list1)
print("\n")

list2=['f','h','a','d','a']
print(list2.sort(reverse=True))
print(list2)
print(list2.count('a'))
print("\n")

list3=[50,41,30.5,20]
print(list3.insert(2,23))
print(list3)
print(list3.remove(41))
print(list3.pop(3))
print(list3)

# check list is palindrom or not

list4=[1,2,3,2,1]
copylist=list4.copy()
copylist.reverse()
if(list4==copylist):
    print("list is palindrom:")
else:
    print("list is not palindrom:")