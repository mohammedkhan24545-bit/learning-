# string = "Hello"

# i = -1                                  # reverse 

# while i > -6:
#     print(string[i],end="")
#     i-=1


# string = "Hello"

# for char in string:    # for loop  reads sequence of charecter 
#     print(char)


# string = "A quick brown fox jumped over the lazy dog."

# b = 0
# for char in string:                # counting of vowels 
#     if char.lower() in "aeiou":
#          b+=1
   
# print(b)


# string = "A quick brown fox jumped over the lazy dog."

# for char in string:
#         a= char.lower()
#         if a not in "aeiou":
#          print(char,end="")


# name, course, date = "Alex Mercer", "Python Learning", "May 20, 2026"
# print(f"================== CERTIFICATE OF COMPLETION ==================")
# print(f"Presented to {name.upper()} for finishing the {course} course.")
# print(f"================== Date Issued: {date} ==================")



# a = int(input("Enter your number: "))

# b = a
# c = 0
# while b>0 :
#     c+=1
#     print(c)



# string = "dev"

# i = 0

# for i in range(len(string)):
#     print(string[i])


# t =int(input())

# for i in range(t):
#     a, b, c = map(int, input().split())

#     if (a + b) / 2 > c:
        
#         print("yes")
#     else:
#         print("No")

# n = int(input())

# for i in range(n):
#     for j in range(n):
#         if i == j:
#             print("* ", end="")
#         else:
#             print("  ",end="")
#     print()

for i in range(1, 5):
    print("*" * i)

