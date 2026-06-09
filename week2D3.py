#ARMSTRONG NUMBER

# # n = int(input("Enter a number: "))
# n=153
# power=0
# temp = n
# while temp >0:
#     temp//=10  # this counts the number digits present
#     power+=1
# print(power)

# sum=0
# temp=n
# while temp >0:
#     last_digit = temp % 10  # this gives me the last digit
#     sum+= last_digit ** power
#     temp//=10

# if sum == n:
#     print("Armstrong number")
# else:
#     print("Not an armstrong")


#PALINDROME

# string = "naman"
# palindrome=True
# right = len(string)-1 
# left= 0

# while left<right:
#     if string[left] != string[right] :
#         palindrome=False
#         break
#     right-=1
#     left+=1
# if palindrome==True:
#     print("palindrome")
# else:
#     print("Not a palindrome")


string = "dev"

i = 0

for i in range(len(string)):
    print(string[i],end=" ")





