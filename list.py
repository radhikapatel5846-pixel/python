#DatavStructure

#List

#syntax of list
#L = [12,13,14,15,26,37,40]
#print(L)

#superpowers of list 

#Heterogenous nature
#a list can store any kind of data type at the same time
#eg
#a = [12,34.2,"hello",[1,2,3],True,(1,2,3),print()]
#print(a)

#ordered

#a = [10,20,30,40,50,]
#print(a[0])
#j = a[0:3]

#mutable

#a = [10,20,3,40,50]

#a[2] = 30
#print(a)

#duplicates
#list can store duplicate items

#a = [12,12,12,12,12,12,12,12,12]

#List traversing
#a = [10,20,30,40,50]

#method 1 -> traversing over elements

#for i in a:
#    print(i)

#method 2 -> iterating over index

#for i in range(len(a)):
#    print(f"{i} -> {a[i]}")

# a=[10,20,30,40,10,10,10,20,20]

# a.append(50)
# print(a)

# b=a.copy()
# b[0]=1000
# print(a)

#print(a.count(10))

#a=[10,20,30,40]

#a.extend() itrable

#a.extend([10,20,30,40])
#a.extend([1,2,3,4,5])
#a.extend(range(100,1001,100))
#a.extend("hello")
#print(a)

#index
# a=[20,30,40,10]
# print(a.index(10))
# print(a)

#insert
#a=[10,20,30,40]
#a.insert(4,50)
#print(a)

#pop
# a=[10,20,30,40]
# print(a.pop(2))
# print(a)

#remove
#a=[10,20,30,400]
#a.remove(400)
#print(a)

#reverse
#a=[10,20,30,40]
#a.reverse(40)
#print(a)

#a.short()
#print(a)
#a.short(reverse=True)
#print(a)

#print the list element in reverse method
# a=[10,23,67,12,45,23,90]
# for  i in range(len(a)-1,-1,-1):
#     print(a[i])

#a.reverse()
#print(a)

#a=[10,23,67,12,45,23,90]
#b=[]

#for i in range(len(a)-1,-1,-1):
#    b.append(a[i])
#print(b)

# a=[20,10,30,40,30,10,20]
# b=[]

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a==b:
#     print("palindromic list")
# else:
#     print("not a palindrome")


# a=[10,20,30,30,20,10]   

# v=len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == a[v]:
#         v=v-1
#     else:
#         print("not a palindrome")    
#         break
# else:
#     print("palindrome")

