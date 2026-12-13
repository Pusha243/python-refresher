# Comprehensions
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# my_list = []
# for n in nums:
#     my_list.append(n * n)
# print(my_list)


# my_list = [n for n in nums]
# print(my_list)

# my_list = [n * n for n in nums]
# print(my_list)


# my_list = map(lambda n: n*n, nums)
# print(my_list)

# my_list = []
# for n in nums:
#     if n%2 == 0:
#         my_list.append(n)
# print(my_list)

# my_list = [n for n in nums if n%2 == 0]
# print(my_list)

# my_list = filter(lambda n: n%2 == 0, nums)
# print(my_list)

# my_list = []
# for letter in 'abcd':
#     for num in range(4):
#         my_list.append((letter,num))
#     print(my_list)

# my_list = [(letter, num) for letter in 'abcd' for num in range(4)]
# print(my_list)

# Dictionary Comprehension

# names = ['Bruce', 'Clark', 'Stark', 'Steve', 'Banner', 'Wanda']
# heros = ['Batman', 'Superman', 'Ironman', 'Captain', 'The Hulk', 'Scarlet Witch']

# my_dict = {}
# for name, hero in zip(names, heros):
#     my_dict[name] = hero
# print(my_dict)

# my_dict = {name: hero for name, hero in zip(names, heros)if name != 'Steve'}
# print(my_dict)

# Set Comprehensions

nums = [1,1,2,1,3,4,3,4,5,5,6,7,8,7,9,9]

# my_set = set()
# for n in nums:
#     my_set.add(n)
# print(my_set)

# my_set = {n for n in nums}
# print(my_set)

# Generator Expressions

nums = [1,2,3,4,5,6,7,8,9,10]

# def gen_func(nums):
#     for n in nums:
#         yield n*n

# my_gen = gen_func(nums)


# my_gen = (n*n for n in nums)

# for i in my_gen:
#     print(i)

# names = ['David', 'Shecaniah', 'Arhshae', 'Sherwin', 'Amouri', 'Sincere', 'Natasha']
# ages = [22, 24, 27, 51, 9, 11, 50]

# family_age = {name: age for name, age in zip(names, ages)}

# print(family_age)


# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# my_list = [n**2 for n in nums]
# print(my_list)

# nums = [2, 4, 6, 8, 10, 12, 1, 3, 5, 7, 9, 11, 13]

# my_list = [n for n in nums if n%2 == 0]

# other_list = [n for n in nums if n%1 == 0]
# si_li = sorted(other_list)
# print(my_list)
# print(si_li)



