# array = [1, 2, 3, 4]
# array[1] = 6
# print(array[1])

# fruits = ["apple", "pineapple"]
# fruits[1] = "mango"
# print(fruits[1])
# fruits.append("banana")
# print(fruits)




# fruits.insert(1, "mewa")
# print(fruits)

# fruits.remove("banana")
# print(fruits)


# index = 0
# while index < len(fruits):
#     print(fruits[index])

#     index += 1





#     fruits = ["apple", "orange", "banana", "cherry", "grapes", "kiwi"]

# fruits_with_a = []   
# i = 0                

# while i < len(fruits):
#     if "a" in fruits[i]:     
#         fruits_with_a.append(fruits[i])
#     i += 1                 

# print(fruits_with_a)

# numbers = [1,2,3,4,5,6,7,8,9,10]

# odd = []
# q = 0

# while q < len(numbers):
#     if numbers[q] % 2 != 0:
#         odd.append(numbers[q])
#     q += 1

# print(odd)



number = [1,2,3,3,3,4,5,6,7,8,9]
unique = []

for x in number:
    if x not in unique:
        unique.append(x)

print(unique)
