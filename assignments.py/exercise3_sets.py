# 1. Create set
beverages = set(("tea", "coffee", "juice"))
print(beverages)

# 2. Add items
beverages.add("water")
beverages.add("milk")
print(beverages)

# 3. Check membership
mySet = {"oven", "kettle", "microwave", "refrigerator"}
print("microwave" in mySet)

# 4. Remove item
mySet.remove("kettle")
print(mySet)

# 5. Loop through set
for item in mySet:
    print(item)

# 6. Add list items to set
mySet = {"pen", "book", "bag", "ruler"}
myList = ["pencil", "eraser"]
mySet.update(myList)
print(mySet)

# 7. Join two sets
ages = {20, 25, 30}
names = {"Cathy", "Brian"}
joined = ages.union(names)
print(joined)
