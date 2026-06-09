# Given a positive integer N, calculate the sum of digits present at even positions
#  (1-based indexing from left to right).?


# n = input()

# t= 0

# for i in range(len(n)):
#     if i % 2 == 0:
#         t += int(n[i])


#  string is called Balanced if all the following conditions are satisfied:

# The number of vowels is equal to the number of consonants.
# No two adjacent characters are the same.
# The string contains at least one uppercase character.
# Given a string S, determine whether it is Balanced or not.


# print(t)

# n = input()
# balance = True
# v=0
# c=0
# upper = False
# for i in range(len(n)):
#     if n[i] in "AEIOUaeiou" :
#         v+=1
#     else:
#         c+=1
#     if i < len(n)-1:
#         if n[i]==n[i+1]:
#             balance= False
#     if n[i].isupper():
#         upper = True
# if v != c :
#    balance= False
# if not upper :
#     balance = False
# if balance : 
#     print("balanced")
# else :
#     print("Not balanced")


# A number is called Stable if the following process eventually reaches 1:

# Take the number.
# Replace it with the sum of squares of its digits.
# Repeat the process.
# If the process enters an infinite loop without reaching 1, 
# then the number is Unstable. Given an integer N,
#  determine whether it is "STABLE" or "UNSTABLE".

# n = int(input())

for i in range(n):
    s = 0
    while n > 0:
        d = n % 10
        s += d * d
        n //= 10
    n = s

    if n == 1:
        print("STABLE")
        break
else:
    print("UNSTABLE")
