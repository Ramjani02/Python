#DICTIONARY BUILD-IN-FUNCTION{key:value}ordered,changeable,key must be unique
students={"name":"ramjnai","name":"ramjuu","studying":"fsd","school":"abc"}
print(students)
print(students["name"],"-->takes last value as final")
print(students.get("studying"))
#modify
food={"morning":"breakfast","afternoon":"lunch","night":"dinner"}
food["morning"]="dosa"
food["snacks"]="pulses"
print(food)

#to print only keys --> .keys()
print(food.keys())

#to print only values -->  .values()
print(food.values())

#to print all keys and values --> .items()
print(food.items())

#pop()
food.pop("snacks")
print(food)

#update()
foods={"favfood":"briyani"}
food.update(foods)
print(foods)