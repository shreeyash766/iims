# name = ["orange", "banana", "orange", "kiwi"]
# print(name)


# my_set = {1, 2, 3}
# my_set.add(4)
# print(my_set)

# my_set.remove(2)
# print(my_set)

# my_set.discard(3)
# print(my_set)


# name = {1, True, 0, False}
# print(name)

num1 = {1,2,3,4,5}
num2 = {10,11,12,13,1}
# num3 = num1.union(num2)
# print(num3)


# num1.update(num2)
# print(num1)

# num3 = num1 & num2 & num3
# print(num3)

num1.intersection_update(num2)
print(num1)


num1 = {1, 2, 3, 4, 5}
num2 = {3, 4, 6}

num4 = num1.difference(num2)   
print(num4)

empty_disc = {
}
my_dict = {
    "name": "Alice",
    "age": 10,
    "city": "new york",
}

mixed_dict = {
    1: "one",
    2: "two",
    (1,2): "tuple"
}

# print(my_dict["name"])
# print(mixed_dict[1])
# print(my_dict.get("address", 1))

# my_dict["age"] = 31
# my_dict["gender"] = "girl"

# print(my_dict["age"])
# print(my_dict["gender"])


# del my_dict


for x in my_dict:
    print(my_dict[x])


    # my_dict.clear()
# student[grades][computer] = 90

student = {
    "name" : "alice",
    "age": 20,
    "grades": {
        "math": 90,
        "science": 80,
        "history": 95,
    },
    "contact": {
        "email": "shreeyashgoof@gmail.com",
        "phone": 9813915284,
    },
}

