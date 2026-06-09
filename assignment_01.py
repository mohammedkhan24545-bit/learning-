#problem 1


# x= input("Enter your name: ")
# y= int(input("Enter you Age: "))
# z= float(input("Enter you percentage: "))

# print(f"Student name: {x}",type(x))
# print(f"Age: {y}",type(y))
# print(f"Percentage: {z}",type(z))


# #problem 2


# age = input("Enter you age: ")
# print("Before conversion: ",type(age))
# updated_age= int(age)
# print("After conversion: ",type(updated_age))


# #problem 3


# x = int(input("Enter a number: "))
# y = int(input("Enter another number: "))

# print(f"Addition: {x+y}")
# print(f"Subtraction: {x-y}")
# print(f"Multipication: {x*y}")
# print(f"Division: {x/y}")
# print(f"Floor division: {x//y}")
# print(f"Modulus: {x%y}")
# print(f"Power: {x**y}")


# #problem 4

# length= int(input("Enter the length: "))
# Breath = int(input("Enter the breath: "))

# print(f"Area: {length*Breath}")
# print(f"Perimeter: {2*(length+Breath)}")


# #problem 5 

# x = int(input("Enter a number: "))
# y = int(input("Enter another number: "))

# print(f"Equal: {x==y}")
# print(f"Not Equal: {x!=y}")
# print(f"Greater Than: {x>y}")
# print(f"Less Than: {x<y}")
# print(f"Greater than or Equal: {x>=y}")
# print(f"Less than or Equal: {x<=y}")

# #problem 6


# x = int(input("Enter your salary: "))

# x+=10000
# print(f"Updated salary: {x}")


# #problem 7 
 

# x = int(input("Enter a number: "))
# y = int(input("Enter another number: "))

# if x>y:
#     print(f"Maximum: {x}")
# elif y>x:
#     print(f"Maximum: {y}")


# #problem 8


# x = 2
# y = 3
# z = 2

# print(f"Result of 2 ** 3 ** 2: {x**y**z}")
# print(f"Result of (2 ** 3) ** 2: {(x**y)**z}")


# #problem 9 


# x = int(input("Enter a number: "))
# y=94

# print(f"Dollar: ${x/y}")


# # problem: 10


# a = int(input("Enter a marks of English    : "))
# b = int(input("Enter a marks of Mathematics: "))
# c = int(input("Enter a marks of socials    : "))
# d = int(input("Enter a marks of EVS        : "))
# e = int(input("Enter a nmarks of computers : "))


# Total = a+b+c+d+e
# print(f"Total:{Total}")
# average = Total/5
# print(f"Average: {average}")
# Percentage= Total/500 * 100
# print(f"Percentage: {Percentage}")


# #problem 11


# a = int(input("Enter a number : "))
# b = int(input("Enter a number : "))
# c = input("Enter a Operator: ")

# if c=="+":
#     print(f"Result: {a+b}")
# elif c=="-":
#     print(f"Result: {a-b}")
# elif c=="*":
#     print(f"Result: {a*b}")
# elif c=="/":
#     print(f"Result: {a/b}")
# else :
#     print("Invalid operator")    


# #problem 12


# Weight = float(input("Enter a weight in kilograms : "))
# Height = float(input("Enter a height in meters  : "))

# BMI= Weight /Height * Height 

# print(f"BMI = {BMI:.2f}")

# if BMI < 18.5:
#     print("Category: Under weight")
# elif BMI < 25 :
#     print("Category: Normal ")
# elif BMI < 30 :
#     print("Category: Over weight")
# else :
#     print("Obese")


# #problem 13


# a = int(input("Enter a units consumed : "))
       

# if a <= 100:
#     b = a * 5
# elif 100< a and a < 200:
#     b = (100*5) + ((a-100)* 7)         
# elif a>200:
#     b = (100*5)+(100 * 7)((a - 200) * 10)

# print(f"Total Bill: {b}")




# #problem 14


# a = input("Enter your passsword : ")


# if len(a)<6 :
#     print("weak Password")
# elif len(a)>6 and len(a)<10:
#     print("Medium Password")
# elif len(a)>10:
#     print("Strong Password")


# #problem 15


# a = input("Enter your Gmail : ")
# updated_name = a.split('@')[1]   
# print(f"Domain name {updated_name}")



# #problem 16


# a = input("Enter your sentence : ")
# b = len(a.split())
# print (f"Word count: {b} ")


# # problem 17


# a = input("Enter your name : ").lower()
# b = int(input("Enter your birth year  : "))


# print(f"{a}_{b}")


# #problem 18


# a = int(input("Enter your salary          : "))
# b = int(input("Enter years of experience  : "))

# if a>=30000 and b>=2:
#     print("Eligible for Loan")
# else :
#     print("Not Eligible for Loan")


# #problem 19


# a = int(input("Enter Gross purshase amount : "))

# b = a * 20/100
# c = a * 10/100

# e = a - b
# f = a - c 

# if a>=5000:
#     print(f"Discount: {b} \n Final price: {e}")
# elif a>=2000:
#     print(f"Discount: {c} \n Final price: {f}")
# else :
#     print ("No discount")


# # problem 20 


# i = input(" Enter your name                 : ").upper()
# a = int(input("Enter a marks of English    : "))
# b = int(input("Enter a marks of Mathematics: "))
# c = int(input("Enter a marks of socials    : "))

# print(f"Name: {i}")
# Total = a+b+c
# print(f"Total:{Total}")
# average = Total/3
# print(f"Average: {average:.2f}")

# if average>=90:
#     print("Grade A")
# elif average>=80:
#     print("Grade B")
# else :
#     print("Grade D")


# # problem 21

# a = int(input("Enter a number: "))

# i= 1 
# if a > 0:
#     while i <=a:
#         print(i,end=" ")
#         i+= 1
# else:
#     print("plese enter postive number")


#problem 22

# a = int(input("Enter a number: "))
# i= 1
# c = 0
# if a > 0:
#      while i <=a:
#         c=c+i
#         i+=1
# print(c)

#problem 23

# a = int(input("Enter a number: "))
# i= 1
# c = 1
# if a > 0:
#       while i <=a:
#          c=c*i
#          i+=1
# print(c)


# problem 24

# n = int(input("Enter a number: "))

# num = 1

# while num <= n:
#     result = 1
#     i = 1

#     while i <= num:
#         result = result * i
#         i += 1

#     print(f"{num}! = {result}")

#     num += 1 
     
    
# problem 25 

a = int(input("Enter a number: "))

i = 1
b = 0

while i <= a:
    if i % 2 != 0:
        b = b + i
    i += 1

print(f"Sum of odd numbers = {b}")






# problem 26



# a = 'hello'
# b = input('Enter you password: ')
# while a != b:
#     b = input("please enter valid password: ")
# print("Access Granted!")




# surpise problem by sunday class

# a = 'hello'
# b = input('Enter you password: ')
# c = 0
# while a != b and c < 5  :
#     b = input("please enter valid password: ")
#     c+=1 
# if a==b:
#     print("access grandent")
# else :
#     print ("access decline!")




