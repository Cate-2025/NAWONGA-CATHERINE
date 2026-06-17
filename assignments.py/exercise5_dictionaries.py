Shoes = {
    "brand": "Nick",
    "color": "black",
    "size": 40
}

# 1. Print shoe size
print(Shoes["size"])

# 2. Change brand
Shoes["brand"] = "Adidas"
print(Shoes)

# 3. Add key/value
Shoes["type"] = "sneakers"
print(Shoes)

# 4. List of keys
print(list(Shoes.keys()))

# 5. List of values
print(list(Shoes.values()))

# 6. Check if key exists
print("size" in Shoes)

# 7. Loop through dictionary
for key, value in Shoes.items():
    print(key, value)

# 8. Remove color
Shoes.pop("color")
print(Shoes)

# 9. Empty dictionary
Shoes.clear()
print(Shoes)

# 10. Copy dictionary
myDict = {"name": "Cathy", "age": 22}
copyDict = myDict.copy()
print(copyDict)

# 11. Nested dictionary
family = {
    "child1": {"name": "Cathy", "age": 22},
    "child2": {"name": "Brian", "age": 25}
}
print(family)
