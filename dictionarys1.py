my_dict = {1:1, 2:4, 3:9, 4:16, 5:25}

print(my_dict)
print(f"The square of {3} is {my_dict[3]}")

my_dict[6] = 36
print(my_dict)
my_dict["6"] = 36
print(my_dict)
print(my_dict["6"])

square_of_6 = my_dict.pop("6")
print(square_of_6)
print(my_dict)

my_dict[7] = 49
print(my_dict)
square_of_7 = my_dict.pop(7)
print(square_of_7)
print(my_dict)

print(my_dict.keys())
print(my_dict.values())
print(my_dict.items())

for key in my_dict:
    if key % 2 == 0:
        print("even key", key)

for values in my_dict.values():
    if values % 2 != 0:        
        print("odd values", values)

for key, value in my_dict.items():
    print(f"{key:>2} has square {value:>2}")


for number in range(7, 26):
    my_dict[number] = number ** 2

print(my_dict)