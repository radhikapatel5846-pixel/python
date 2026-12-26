#functions

#a=121
#b=435
#c=781
#d=565

#copy=a
#rev=0
#while a>0:
#    rev=rev*10 +a%10
#    a=a //10

#if copy == rev:
#    print("palindrome number")
#else:
#    print("not a palnidrome number")


#the problem is be cannot use this for multiple variable.
#it can only be used for one variable

#subbuild functions

#example:-

#print()
#input()
#int()
#float()

#user defined functions

#def hello():
#    print("hello how are you doing")

#hello()
#hello()
#hello()
#hello()
#hello()

# def palindrome(a:int): # a is the perameter
#     copy=a
#     rev=0
#     while a>0:
#      rev=rev*10 +a%10
#      a=a //10
#     if copy == rev:
#         print("palindrome number")
#     else:
#         print("not a palindrome number")

# a=121
# b=235
# c=781
# d=565
# palindrome(a)
# palindrome(b)
# palindrome(c)
# palindrome(d)

# import random

# secret=random.randint(1,100)

# attemts = 0
# guess = None
# print("guess the number between 1 and 100")

# while guess != secret:
#     guess=int(input("enter your gussed number"))
#     attemts += 1

#     if guess < secret:
#        print("Too low")
#     elif guess > secret:
#        print("To high")

# print("correct ! you gussed")


# import random
# score=0
# guess=input("enter your head or tail'('h'/'t')'")

# while guess == random.choice(['h','t']):
#     score +=1
#     print("correct",score)
#     guess = input("Head or tails", '(h/t)')
# print('wrong ! game over')

