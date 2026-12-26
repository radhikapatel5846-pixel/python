#question 1) Electric bill calculator.

#problem statement:
#write a python to calculate an electricity bill
#ask the user to enter the number of electricity units consumed
#use these rules 
#up to 100 units: Rs 5 per unit.
#101-200 units: Rs 7 per units.
#above 200 units: Rs 2000, give a 10% discount.
#finally,display the total bill,discount,and final bill.

#unit=int(input("enter the units that:-"))
#if unit<=100:
#    bill=unit*5
#elif unit <=200:
#    bill=unit*7
#else:
#    bill=unit*10
#print(f"my bill is{bill}")        

#check discount
#if bill > 2000:
#    discount = bill* 10/100
#else:
#    discount=0

#final_bill=bill - discount

#print("total bill:",bill)
#print("discount:", bill)
#print("final bill:", final_bill)

#question2) movie ticket booking system.
#problem statement
#write a python program for a movie ticket booking system.
#ask the user to enter their age, movie type (2D,3D)and number of ticket

#Ticket prices:
#2D ticket Rs 200.
#3D ticket Rs 300.

#discount rules:
#Below 12 year: 30% discount
#60 year or above: 40% discount
#Everyone else: no age-based discount
#If the user book more than 5 ticket, give an additional Rs 100 discount on the total bill.
#Display the total amount, discount,and final amount.

#age=int(input("enter your age:-"))
#movie_type=input("enter the movie type (2D or 3D):-")
#num_tickets=int(input("enter the number of tickets:-"))

#ticket prices
#if movie_type == "2D":
#    price=200
#elif movie_type == "3D":
#    price=300
#else:
#    print("invalid movie type")
#    exit()

#calculate total amount
#total_amount = price * num_tickets

#age-based discount
#if age <= 12:
#    discount = total_amount * 30 / 100
#elif age >= 60:
#    discount = total_amount * 30 / 100
#else:
#    discount = 0

#additional discount for booking  more than 5 tickets
# if num_tickets > 5:
#   discount +=100

#calculate final amount
#final_amount = total_amount - discount

#print("total amount:",total_amount)
#print("discount:",final_amount)
#print("final amoun:", final_amount)

#Question 17) count special character in a string 

#Take a string as input and count how many special characters are present in it.
#A special is anything that is not a letter (a-z,A-Z),not a digital (0-9)and not a space.

#Example:
#Input:"Hi! call me @9am today."
#output:total special character: 3(!,@,#)

#text = input("Enter a string:")
#special_count = 0
#for ch in text:
#   if 'A' <= ch <= 'Z' or '0' <= ch <= '9' or ch == ' ':
#       continue
#   special_count += 1

#print("Total special character:",special_count)

#Question 18) sum of squares of even numbers
#Take an integer N as input and calculate the sum of the squares of all even numbers from 1 to n.
#Example:
#Input:6
#Output:56(Explanation: 2*2+4*4+6*6=4+16+36=56)

#n=int(input("Enter your number:-"))
#total_sum=0
#for i in range(1,n+1):
#   if i%2==0:
#       total-sum=total_sum+(i*i)
#print(total_sum)

#Question 19) product of odd number from 1 to N
#Take an integer N as input and calculate the product of all odd number from 1 to N.
#Example:
#Input:7
#Output:105(Explanation: 1*3*5*7=105)

#n=int(input("Enter your number:-"))
#total_sum=0
#for i in range(1,n+1):
#   if 1%2==0
#       total-sum=total_sum+(i*i)
#print(total_sum)








