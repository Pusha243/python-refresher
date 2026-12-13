# Sorting

# li = [9,1,8,2,7,3,6,4,5]

# s_li = sorted(li, reverse=True)
# print(f"Sorted Variable:\t{s_li}")

# li.sort(reverse=True)

# print(f"Original Variable:\t{li}")

# tup = (9,1,8,2,7,3,6,4,5)
# s_tup = sorted(tup)
# print(f"Tuple\t{s_tup}")

# dic = {'name': 'David', 'job': 'air maintenence', 'age': None, 'os': 'Windows'}
# si_dic = sorted(dic)
# print(f"Dict\t {si_dic}")

# li = [-2,0,-1,2,-3,3,4]
# s_li = sorted(li, key=abs)
# print(s_li)

# class Employee():
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.salary = salary

#     def __repr__(self):
#         return '({},{},${})'.format(self.name, self.age, self.salary)

# from operator import attrgetter

# e1 = Employee('Dave', 28, 20000)
# e2 = Employee('Michael', 48, 75000)
# e3 = Employee('Tee', 31, 40000)

# employees = [e1,e2,e3]

# # def e_sort(emp):
# #     return emp.salary

# s_employees = sorted(employees, key=attrgetter('age'))

# print(s_employees)

phonebook = {'David': '813-8264', 'Sherwin': '738-9027'}
# inverted = {number: name for name, number in phonebook.items()}

# print(inverted)

# students = [
#     {'name': 'David', 'age': 22, 'grade': 88},
#     {'name': 'Jordy', 'age': 20, 'grade': 78},
#     {'name': 'Adonya', 'age': 21, 'grade': 100}
# ]

# by_age = sorted(students, key=lambda student: student['age'])
# print(by_age)

# by_grade_des = sorted(students, key=lambda student: student['grade'], reverse=True)
# print(by_grade_des)

# countries = {
#     'Bahamas': 'Nassau',
#     'France': 'Paris',
#     'Japan': 'Tokoyo'
# }

# by_country = {}
# for country, capital in sorted(countries.items(), reverse=True):
#     print(f"{country}: {capital}")

# for key, value in countries.items():
#     print("\n---Capitial and Country---")
#     print(f"{value}:\t {key}")

# people = [
#     {'name': 'Adonya', 'age': 21},
#     {'name': 'David', 'age': 22},
#     {'name': 'Gwen', 'age': 16},
#     {'name': 'Miles', 'age': 15}
# ]

# teens = [person for person in people if person['age'] < 18]
# adults = [person for person in people if person['age'] >= 18]

# for teen in teens:
#     print(teen)

# for adult in adults:
#     print(adult)
