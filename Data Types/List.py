#"LIST BUILD-IN-FUNCTIOS   [allow dupllicates,changeable,ordered]-------------------->>>>>>>>>>>>>>>>"
fruits=["apple","banana","cherry","green apple",]
fruits[0]="pinapple"
print("Modify Elements:",fruits)
fruits.append("orange")
print("Append (add at last):",fruits)
fruits.insert(1,"dragon fruit")
print("Insert(add in specific place we mentioned):",fruits)
fruits.remove("green apple")
print("Remove (the item we mentioned):",fruits)
fruit=["apple","banana","cherry"]
print("pop(will remove the last element):",fruit)
fruit.pop()
print(fruit)
print("Sort(print in assending order):")
fruits.sort()
print(fruits)
print("Reverse(print in a reverse order):")
fruits.reverse()
print(fruits)