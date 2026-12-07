# Loops and Interation

'''Infinite loop, Don't do this Please ''' 
# x = 0
# while True:
    
#      print(x)
#      x += 1

'''With a Break'''
# total = 0 

# number = float(input("Enter a number (0 to quit): "))

# while number != 0:
#     number = float(input("Enter a number (0 to quit): "))

#     if number == 0:
#         break

#     total += number
    
# print(f"The total is: {total}")



'''Without a break '''
# num = 0

# number = float(input("Enter a number (0 to stop): "))

# while number != 0:
#     num += number
#     number = float(input('Enter a number (0 to stop): '))

# print(f"The total is {num}")


# '''While Loops'''
# x = 0
# while True:
#     if x == 5:
#         break
#     print(x)
#     x += 1





'''For Loops'''
# for i in range(1, 11):
#     print(i)




# nums = [1, 2, 3, 4, 5]

# for num in nums:
#     for letter in 'abc':
#         print(num, letter)

    # if num == 3:
    #  print("Found!")
    #  continue
    # print(num)


total = 0
while True:
    n = float(input("Amount (0 to stop): "))
    if n == 0:
        break
    total += n
print(f"Total: {total:.2f}")

for price in [4.0, -1, 2.5]:
    if price < 0:
        continue
    print(price)

