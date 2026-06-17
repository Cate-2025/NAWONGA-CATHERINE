# 1. Create list and output 2nd item
names = ["Alice", "Brian", "Cathy", "David", "Eva"]
print(names[1])

# 2. Change first item
names[0] = "Alex"
print(names)

# 3. Add sixth item
names.append("Frank")
print(names)

# 4. Add "Bathel" as 3rd item
names.insert(2, "Bathel")
print(names)

# 5. Remove 4th item
names.pop(3)
print(names)

# 6. Negative indexing (last item)
print(names[-1])

# 7. Range of indexes
new_list = ["one", "two", "three", "four", "five", "six", "seven"]
print(new_list[2:5])

# 8. Copy list
countries = ["Uganda", "Kenya", "Tanzania", "Rwanda"]
countries_copy = countries.copy()
print(countries_copy)

# 9. Loop through countries
for country in countries:
    print(country)

# 10. Sort animals
animals = ["zebra", "lion", "elephant", "giraffe", "antelope"]
print(sorted(animals))          # ascending
print(sorted(animals, reverse=True))  # descending

# 11. Animals with 'a'
for animal in animals:
    if "a" in animal:
        print(animal)

# 12. Join two lists
first_names = ["Cathy", "Brian"]
second_names = ["Nawonga", "Smith"]
full_names = first_names + second_names
print(full_names)
