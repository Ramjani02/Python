
#SET BUILD-IN-FUNCTIONS{don't allow duplicates,changeable,unordered}
colors={"white","pink","blue","purple"}
print(colors)
colors.add("black")
print("Add(for adding items):",colors)
colors.remove("blue")
print("Remove(for removing items):",colors)
colors.discard("purple")
print("Discard(like remove):",colors)

colours={"white","pink","blue","sky  blue"}
colours.pop()
print("pop(can remove any item in each time):",colours)

set1={1,2,3,4}
set2={3,4,5,6}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))
print(set2.difference(set1))