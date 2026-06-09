# "for loop with conditions
# while loop syntax and mechanics
# for vs while comparison
# break, continue, pass"

# text = "Python"

# print(text[0])
# print(text[1])
# print(text[5]).remove()

#factorial 

# n = int(input("Enter a number: "))
# result=1
# while n>0:
#         result *= n
#         n-=1
# print(result)


n = int(input("Enter a number: "))
num = 1 
while num <=n:
    temp= num
    result=1
    while temp>0:
        result*=temp
        temp-=1
    
    print(result)
    num+=1