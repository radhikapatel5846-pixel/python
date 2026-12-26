#control flow statements loop

#two types of loops
#1) for loop
#2) while loop

#for loop

#range(start,stop,step)

#a=range(1,11)

#for var in a:
#   print(var)

#a=range(1,1001)
#print(a)

#for var in a:
#    print("radhika")

#for i in range(1,1001):
#    print("i")

#20->70
#-20->20
#80->-50

#for i in range(20,71,1):
#    print(i)

#for i in range(-20,21):
#    print(i)

#for i in range(80,-51,-1):
#    print(i)

#print the table of 5
#for i in range(5,51,5):
#    print(5*i)

#table of 7
#for i in range(7,71,7):
#    print(7*i)

#table of a
#a=int(input("tell your number:-"))

#for i in range(a,a*10+1,a):
#    print(a*i)


#n=int(input("enter the number:-"))

#for i in range(n):
#    print("hello world")

#print natural number up to n
#n=int(input("enter the number"))

#for i in range(1,n+1):
#    print(i)


#n=int(input("enter the number"))
#for i in range(n,0,-1):
#    print(i)

# print a table
#n=int(input("enter the number"))
#for i in range(1,11):
#    print(f"{n}*{i}={n*i}")

#sum of numbers.

#n=int(input("enter the number"))
#sum=0
#for i in range(1,n+1):
#    sum=sum+i
#print(f"your sum till {n} is {sum}")

#factorial of a number.

#n=int(input("enter the number"))
#fact=1

#for i in range(1,n+1):
#    fact=fact*i
#print(f"your fact till {n} is {fact}")

#n=int(input("tell your number"))

#sum=0

#for i in range(1,n//2+1):
#    if n%i==0:
#        sum=sum+i

#print(sum)

#if sum==n:
#    print("perfect number")
#else:
#    print("not a perfect number")

#break,continue,else

#for i in range(1,6):
#    if i==3:
#        break
#    print("how are you")
#    print("what is your name")
#     print("what is your age")


#for i in range(1,6):
#    if i==3:
#        continue
#    print("how are you")
#    print("what is your name")
#    print("what is your age")



#for i in range(1,6):
#    print("how are you")
#    if i==3:
#        break

#else:
#    print("break was not encounter")


#for i in range(1,6):
#    print("how are you")
#    if i==7:
#         break

#else:
#    print("break was not encounter")

#prime number question

#approach1

#n=int(input("tell your number"))
#cout=0

#for i in range(1,n+1):
#    if n%i==0:
#        count=count+1

#if count==2:
#    print("prime number")
#else:
#    print("composite number")

#approach 2

#n=int(input("tell your number"))

#for i in range(2,n//2+1):
#    if n%i==0:
#        print("your number is composite")
#        break
#else:
#    print("your number is prime")

#HCF of 2 numbers
#a=int(input("please tell your first number"))
#b=int(input("please tell your second number"))

#if a>b:
#    for i in range(b,0,-1):
#        if a%i == 0 and b%i == 0:
#            print(f"HCF is{i}")
#            break
        
#else:
#    for i in range(a,0,-1):
#        if a%i == 0 and b%i == 0:
#            print(f"HCF is {i}")
#            break

#LCM of 2 numbers
#a=int(input("please tell your first number"))
#b=int(input("please tell your second number"))

#if a>b:
#    for i in range(1,a+1):
#        if a*i % b == 0:
#            print("LCM is {a*i}")
#            break

#else:
#    for i in range(1,a+1):
#        if b*i % a == 0:
#            print("LCM is {a*i}")
#            break

#while loop

#a=0
#while True:
#    print(a)
#    a=a+1

#a=0
#while a <= 100:
#    print(a)
#    a=a+1

#a=1
#while a <=1000:
#    print(a)
#    a=a+2

#n = 451
#print(n%10)
#n = n // 10
#print(n%10)
#n = n // 10
#print(n%10)
#n = n // 10

#print(n)


#n = int(input("please tell your number:-"))

#while n > 0:
#    print(n%10)
#    n = n // 10


#n = int(input("please tell your number:-"))

#sum=0

#while n > 0:
#    sum = sum + n%10
#    n = n // 10

#print(sum)

#print the number in reverse order

#n=int(input("please tell your number:-"))
#n = 629
#rev=0
#while n > 0:
#    rev= rev*10 + n%10
#     n = n//10

#print(rev)

#print the number in reverse order and check whether it is palindrome or not

#n=int(input("please tell your number:-"))  
#copy=n
#rev=0
#while n>0:
#     rev= rev*10+ n%10
#     n= n//10

#if copy == rev:
#     print("palindrome number")
#else:
#     print("not a palindrome number")

#strong number
#n=int(input("tell your number"))

#while n>0:
#    print(n%10)
#    n=n//10


#n=int(input("enter your number"))

#while n>0:
#    z=n%10
#    fact=1
#    for i in range(1,z+1):
#        fact=fact*i
#    print(fact)

#n = n //10

#n=int(input("tell your number"))
#copy=n
#sum=0
#while n>0:
#    z=n%10

#    fact=1
#    for i in range(1,z+1):
#        fact=fact*i
#    sum=sum+fact
#    n=n//10
#if copy==sum:
#    print("your number is strong")
#else:
#    print("not a strong number!")


#find all the digits that are prime in a number

#n=1234560897654321
##while n>0:
#    z=n%10
#    if z == 3 or z == 2 or z == 5 or z == 7:
#        print(z)
#    n=n//10


#find all the primr numbers in range from 1-n.
#n=int(input("tell your number"))
#n=17

#for i in range(2,n//2+1):
#    if n%i == 0:
#        print("not a prime number")
#        break

#else:
#    print("prime")


#n=int(input("tell your number"))
#for j in range(2,n+1):
#    n=j
#for i in range(2,n//2+1):
#    if n%i == 0:
#         break
#else:
#    print(n)

#print all the strong number in a range (1-n).

# a=int(input("tell your range"))
# for j in range (1,a+1):
#     n=j
#     copy=n
#     sum=0

# while n > 0:
#     z = n%10
#     fact = 1
#     for i in range(1,z+1):
#         fact=fact*i

# sum=sum+fact
# n=n //10
# if sum == copy:
#     print("copy")

