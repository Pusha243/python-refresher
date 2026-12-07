# Fucnctions 

# def happy_anniversary(name = "sonya"):
#     print(f"Happy anniversary {name.title()}!")
#     print("Hope you have a great day!")
#     print("Can't believe we been together so long.")
#     print("The love we have is too strong.")

# happy_anniversary()

# def power_of_two(number):
#     print(number ** 2)

# power_of_two(12)
# power_of_two(4)
# power_of_two(15)
# power_of_two(7)

# DRY: Don't Repeat Yourself

def hello_func(greeting, name = 'You'):
    return "{}, {}".format(greeting, name)

# print(hello_func('Hola', name = "Bobby"))

# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# courses = ["Math", 'Art']
# info = {'name': 'Ned', 'age': 23}

# student_info(*courses, **info)


# month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# def is_leap(year):
#     '''Return True for leap years, False for non-leap years'''
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# def days_in_month(year, month):

#     if not 1 <= month <= 12:
#         return "Invalid Month"

#     if month == 2 and is_leap(year):
#         return 29

#     return month_days[month]

# print(days_in_month(2024, 2))


# def calculate_total(price: float, tax_rate: float = 0.07):
#     return round(price * (1 + tax_rate))

# print(calculate_total(500))
# print(calculate_total(60, 0.20))
# print(calculate_total(tax_rate=0.05, price=40))

def calculate_bill(subtotal: float, people: int,  tip_percent: float = 0.10) -> float:
    total_with_tip = subtotal * (1 + tip_percent)
    return total_with_tip / people

print(calculate_bill(50.00, 4, 0.20))








