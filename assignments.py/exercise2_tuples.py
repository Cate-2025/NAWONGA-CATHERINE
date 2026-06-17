x = ("samsung", "iphone", "tecno", "redmi")

# 1. Favorite brand
print(x[0])   # Example: samsung

# 2. Negative indexing
print(x[-2])

# 3. Update "iphone" to "itel"
temp = list(x)
temp[1] = "itel"
x = tuple(temp)
print(x)

# 4. Add "Huawei"
temp = list(x)
temp.append("Huawei")
x = tuple(temp)
print(x)

# 5. Loop through tuple
for phone in x:
    print(phone)

# 6. Remove first item
temp = list(x)
temp.pop(0)
x = tuple(temp)
print(x)

# 7. Tuple constructor
cities = tuple(("Kampala", "Entebbe", "Gulu", "Mbarara"))
print(cities)

# 8. Unpack tuple
(city1, city2, city3, city4) = cities
print(city1, city2, city3, city4)

# 9. Range of indexes
print(cities[1:4])

# 10. Join two tuples
first_names = ("Cathy", "Brian")
second_names = ("Nawonga", "Smith")
full_names = first_names + second_names
print(full_names)

# 11. Multiply tuple
colors = ("red", "blue")
print(colors * 3)

# 12. Count occurrences
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
print(thistuple.count(8))
