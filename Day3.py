# arr=[1,2,3,4,5]

# for i in arr:
#     print(i)

# for i in range(len(arr)): 
#     print(arr[i])


# name = input("Enter your name: ")
# age= int(input("Enter your age: "))
# major= input("Enter your major: ")
# name=name.capitalize()
# if age < 18 :
#     print(f"Hello {name} You're Under Age")
# elif age>=18 and age<=30 :
#     print(f"Hello {name} You're Qualified")
# else:
#     print(f"Hello {name} You're Not Acceptable")
    



# name = input("Enter your name: ")
# age= int(input("Enter your age: "))
# coursename= input("Enter your course name: ")

# print(f"My name is {name} , and iam {age} years old. iam engaged in learning {coursename}")
# print("My name is {0} , and iam {1} years old. iam engaged in learning {2}".format(name,age,coursename))




'''
Data variables
--------------
1) List  => [1,2,3]  => indexed
2) Tuple => (1,2,3)  => Don't change  
3) Set => {1,2,3}  => update by loop not indexed
4) Dictionary => {"a":1, "b":2 , "C":3} => {key:value}
---------------------------------------
'''


# name=["ahmed","mohamed","mahmoud"]
# name.append("sa3ed")
# print(name)
# print(name.index("ahmed"))
# print(name.pop(2))
# name.reverse()
# print(name)



# name = {"name":"ahmed", "age":20}
# print(name["name"])
# name["age"]=21
# print(name["age"])



# data= [
#     {"name":"Ahmed", "age":20},
#     {"name":"Mohamed", "age":22},
#     {"name":"Mahmoud", "age":19},
#     {"name":"Sa3ed", "age":25}   
# ]
# print(data[0]["name"])

# for i in range(len(data)):
#     print(data[i]["name"])



# color = ["red","yellow","green"]
# ask = input("Guess Color: ")
# for i in color:
#     if ask == i:
#         print("Nice, that's already one of colors")
#         break
#     else:
#         color.append(ask)
#         print(color)
#         break



# temp=(23,30,35)

# ask=int(input("Enter Day (1,2,3): "))

# for i in range(len(temp)):
#     if ask==1:
#         print(23,"Hot Today")
#         break
#     elif ask==2:
#         print(30,"Warm Day")
#         break
#     else:
#         print(35,"Cool Day")
#         break



# temp=(23,30,35)

# ask=int(input("Enter Day (1,2,3): "))
# for i in range(len(temp)):
#     if ask==i+1:
#         print(temp[i])
#         break





# products = {"milk":25,"bread":15,"cheese":40}

# ask=input("Enter product: ")

# if ask in products:
#     print(f"Product found, price is {products[ask]}")
# else:
#     price=int(input("Enter price: "))
#     products[ask]=price
#     print(products)



# list1=[10,20,30]
# list2=[15,20,25]

# ask = int(input("Enter index number (0,1,2): "))

# if list1[ask]>list2[ask]:
#     print("list1 has a bigger value")
# elif list1[ask]<list2[ask]:
#     print("list2 wins at this position")
# else: 
#     print("equalized value")



# seut = {"apple","banana"}

# while True:
#     ask = input("Enter a fruit name: ")
#     if ask in seut:
#         print("Already added! ")
#     elif ask=="exit":
#         break
#     else: 
#         if len(seut)<4:
#             seut.add(ask)
#             print(seut)
#         else:
#             print("Big Fruit Basket Now!")






# name="ahmed"

# print(name[:-1])
# print(name[-1])
# print(name[2:-1])
# print(name[::2])
# print(name[::-1])

# print(name.capitalize())
# print(name.upper())
# print(name.count("a"))
# print(name.find("m"))
# print(name.replace("a","o"))
# print(name.split('m'))



# name = input("Enter a sentence: ")
# print(name.capitalize())
# print(name.upper())
# print(name.lower())
# print(name.swapcase())
# print(name.title())



# name = input("Enter a sentence: ")
# word= input("Enter your word to check count")
# print(name.count(word))
# replace= input("Enter new word to replace old word: ")
# print(name.replace(word,replace))




name = input("Enter a sentence: ")

print(name.split())
print(name[0:5])
print(name[-3:])
print(name[::-1])



