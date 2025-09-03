# def add():
#     a = 10
#     b = 20
#     result = a + b
#     print(result)

# add()

# def add(a,b):
#     result = a + b
#     print(result)

# x = 10
# y = 20
# add(x,y)

# def add():
#     a = 10
#     b = 20
#     result = a + b
#     return result
# final_value = add()
# print(final_value)


# def calculate(a,b):
    
#     result = a + b 
#     result2 = a - b
#     return result
# last_value = calculate(10,20)
# print(last_value)

# def get_stats(number):
#     min_value = min(numbers)

#     return min_value

#     numbers = [1,2,3,4,5,65]

#     min_value = get_stats(numbers)

#     print("maximium value:", stats['min'])

#     get_stats()



# def calculate(a, b = 10, c = 20):
#     result = a + b
#     result2 = a - b
#     return result
# final_value = calculate(10)
# print(final_value)

# # 
# def calculate(*args):
#     print(args)
# calculate(10,20,30)


# def calculate(**kwargs):
#     print(kwargs)
# calculate(a=10,b=20,c=30,d=40)


# def calculate(*args,**kwargs):
#     print(kwargs)
#     print(args)
#     calculate(10,20,30, a=10,b=20)

#inheritance

#abstraction and access specifiers

#polymorphism

import matplotlib.pyplot as plt

# Normal numbers (1–10)
x = [1,2,3,4,5,6,7,8,9,10]
y = x   # just same values for plotting

# Prime numbers up to 11
x1 = [2,3,5,7,11]
y1 = x1

# Plot normal numbers (red solid line)
plt.plot(x, y, marker='o', linestyle='-', color='r', label='Numbers')

# Plot prime numbers (blue dashed line)
plt.plot(x1, y1, marker='o', linestyle='--', color='b', label='Prime Numbers')

# Labels and title
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Prime Numbers vs Normal Numbers')


# Legend
plt.legend()

# Show graph
plt.show()
