#set datatype
"""
add()Adds an element to the set
clear()	 	Removes all the elements from the set
copy()	 	Returns a copy of the set
difference()	-	Returns a set containing the difference between two or more sets
difference_update()	-=	Removes the items in this set that are also included in another, specified set
discard()	 	Remove the specified item
intersection()	&	Returns a set, that is the intersection of two other sets
intersection_update()	&=	Removes the items in this set that are not present in other, specified set(s)
isdisjoint()	 	Returns True if NO items of this set is present in another set
issubset()	<=	Returns True if all items of this set is present in another set
 	<	Returns True if all items of this set is present in another, larger set
issuperset()	>=	Returns True if all items of another set is present in this set
 	>	Returns True if all items of another, smaller set is present in this set
pop()	 	Removes an element from the set
remove()	 	Removes the specified element
symmetric_difference()	^	Returns a set with the symmetric differences of two sets
symmetric_difference_update()	^=	Inserts the symmetric differences from this set and another
union()	|	Return a set containing the union of sets
update()	|=	Update the set with the union of this set and others
"""
# set1={1,2,3,3}
# set1.add(0)
# print(set1)


# set1 = {1,2,3}
# set2 = {1,3,4}
# print(set1|set2)

# set1 = {1,2,3}
# set2 = {1,3,4}
# print(set1&set2)


# list1 = [1, 2, 3,3]

# if len(list1) == len(set(list1)):
#     print("No Duplicate")
# else :
#     print("Duplicate ")


# dictionary

"""
clear()      	Removes all the elements from the dictionary
copy()	        Returns a copy of the dictionary
fromkeys()   	Returns a dictionary with the specified keys and value
get()	        Returns the value of the specified key
items()      	Returns a list containing a tuple for each key value pair
keys()       	Returns a list containing the dictionary's keys
pop()	        Removes the element with the specified key
popitem()   	Removes the last inserted key-value pair
setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
update()	    Updates the dictionary with the specified key-value pairs
values()	   Returns a list of all the values in the dictionary
"""

#dictionary data type 

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# # x = thisdict["year"]
# print(thisdict)

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict.get("brand"))

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict["colour"] = "white"
# x=thisdict.keys()
# print(x)
# # print(thisdict)

# choice = {
#     1: "Coke",
#     2: "Fanta",
#     3: "Pepsi"
# }

# price = {
#     "Coke": 40,
#     "Fanta": 35,
#     "Pepsi": 30
# }
# currency =(1, 2, 5, 10, 20)

# print ("Welcome!\nThis is all what we have today.")

# for i in choice :
#     print(f"{i}: {choice[i]} - ₹{price[choice[i]]}")

# current_choice = int(input("Enter your choice between 1 to 3: "))

# while not choice.get(current_choice):
#     current_choice= int(input("Please enter a valid choice: "))

# item_price = price[choice[current_choice]]

# while item_price>0:
#     print(f"Amount Due: {item_price}")
#     current_amount = int(input("Insert Coin: "))

#     while current_amount not in currency:
#                 current_amount = int(input("Please insert an accepted amount: "))
#     item_price = item_price - current_amount


# if item_price == 0:
#    print(f"Enjoy your {choice[current_choice]}!")
# else:
#    print(f"Please collect your change of ₹{abs(item_price)} and enjoy your {choice[current_choice]}!")

# choice = {
#    1: {"name": "Coke", "price": 40},
#    2: {"name": "Fanta", "price": 35},
#    3: {"name": "Pepsi", "price": 30}
# }


# valid_denom = [1, 2, 5, 10, 20]
# print("Welcome!\nThis is what we offer today:")


# for i in choice:
#    print(f"{i}: {choice[i]["name"]} - ₹{choice[i]["price"]}")


# current_choice = int(input("Please enter your choice between 1 and 3: "))


# while not choice.get(current_choice):
#    current_choice = int(input("Please enter a valid choice: "))


# print(f"Thank you for choosing {choice[current_choice]["name"]}.")


# due = choice[current_choice]["price"]
# while due > 0:
#    print(f"Amount Due: {due}")
#    coin = int(input("Insert coin: "))
#    while coin not in valid_denom:
#        coin = int(input("Please enter a legal coin: "))
#    due -= coin


# if due == 0:
#    print(f"Enjoy your {choice[current_choice]["name"]}!")
# else:
#    print(f"Please collect your change of {abs(due)} and enjoy your {choice[current_choice]["name"]}!")






