"""Bill Spilter V2 """

# 1. Ask for a bill, the tip and how many people

bill = float(input("What is the bill? "))
people = int(input("number of people splitting the bill: "))
tip_percent = float(input("what is the tip percentage %: ")) 

# 2. Check if the bill is negative
if bill < 0: 
    print("Error: The bill can't be negative.")
    
# 3. Check if the number of people is negative
elif people <= 0:
    print("Error: You need at least one dude to pay the bill.")

# 4. Check if the tip percentage is negative.
elif tip_percent < 0:
    print("Error: The tip percentage can't be negative.") 

# 5. Convert the tip into a decimal if neccessary.
else:
    if tip_percent > 1:
        tip_rate = tip_percent / 100
    else:
        tip_rate = tip_percent

    if tip_rate > 1:
                print("Error: the tip cannot exceed 100%")
              
    else:               
   # 6. Calculate the tip amount, total bill, and person's share
        tip_amount = bill * tip_rate
            
        total = bill + tip_amount
            
        share = total / people

        # 7. Print the output and format
        print("\n----Receipt Summary----")
        print(f"Original bill: {bill:.2f}")
        print(f"Tip amount: ${tip_amount:.2f}")
        print(f"Total with tip: ${total:.2f}")
        print(f"The number of people at the table: {people}")
        print(f"Each person pays: ${share:.2f}")

        





