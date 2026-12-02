tup=(0,1,2,3,3,4,5,6,7)
print(type(tup),tup)
print(tup[0:5])
tup.count(3)
print(tup.count(3))
tup.index(3,3,6)
print(tup.index(3,3,6))

temp=list(tup)
temp.append(89)
temp.pop(3)
temp[7]=899
tup=tuple(temp)
print(tup)

tup1=("Vighnesh",)
tup2=("Sarang",)
tup3=tup1+tup2
print(tup3)
