a = int(input("Enter your number: "))

c = 1
while a>=c :
    print(c,end=" ")
    c+=1


problem 2 

Write a program to print all even numbers between 1 and N using a for loop. 

a = int(input("Enter your number: "))

for i in range(1,a):
        if i % 2 == 0:
                print(i)


problem 3

string = input()

i = -1                                  # reverse 

while i >= -len(string):
    print(string[i],end="")
    i-=1


string = input()

print(string[::-1])


problem 4

a = int(input("Enter a interger: "))
result=0
temp = 1

while a >= temp:
    result += temp
    temp+=1
print(result)


problem 5

x = int(input("Enter a number: "))

i = 1

while i<=10:
    print(f"{x}x{i}={x*i}")
    i+=1


problem 6

a = input("Enter a number: ")

i=0

while i< len(a):
    i+=1
print(i)


problem 7

a = int(input("Enter a ODD number: "))
for i in range(a+1):
    if i % 2 != 0:
        print(i,end=" ")

PROBLEM 8

n = input("Enter a number: ")
palindrome = True
left=0
right= len(n)-1

while left < right:
    if  n[left]!= n[right]:
        palindrome=False
        break
    left+=1
    right-=1

if palindrome==True:
    print("Palindrome")
else:
    print("Not a palindrome")


PROBLEM 9 

n = int(input("Enter a number: "))

result=1
while n>0:
        result*=n
        n-=1
print(result)


PROBLEM 10

a = input("Enter a number: ")

for i in a:
    print(i,"\n")




PROBLEM 11


n = int(input("Enter a number: "))


reverse= 0

while n> 0:
    d=n%10
    reverse=reverse*10+d
    n//=10
print(reverse)


PROBLEM 12

n = input("Enter a string: ")
c=0
for i in n:
   if i.lower() in "aeiou":
    c+=1
print(c)

PROBLEM 13

n=153
temp=n
p = 0

while temp > 0:
      temp//=10
      p+=1
print(p)

temp = n
sum=0
while temp>0:
      last_digit=temp%10
      sum+=last_digit**p
      temp//n
if sum == n:
    print("Armstrong number")
else:
    print("Not an armstrong")


PROBLEM 14

n ="computer"

print(n[::2])
       

PROBLEM 15

n = int(input())

i = 0

while n>0:
    last_digit= n % 10
    i+= last_digit
    n//=10
print(i)


PROBLEM 16

for i in range(1, 5):
    print("*" * i)

PROBLEM 17

n = input()

a = 0

for i in n :
    if int(i)>a:
        a=int(i)

print(a)


PROBLEM 18
a="hello"
print(a[1:]+a[0])

a="hello"
print(a[-1]+a[:-1])

PROBLEM 20

s = input()

upper = 0
lower = 0

for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase:", upper)
print("Lowercase:", lower)