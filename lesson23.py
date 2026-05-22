#Множество - set, они уникальны(жалгыз)
#Обозначается с фигурной скобкой {}

# a = {1, 1, 1, 1, 22, 22, 3, 3, 3, 4, 5}
# print(a)


# thisset = {"apple", "banana", "cherry", "apple"}
# print(thisset)


# thisset = {"apple", "banana", "cherry", True, 1, 2}
# print(thisset)

# thisset = {"apple", "banana", "cherry", False, True, 0}
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# print(len(thisset))


# myset = {"apple", "banana", "cherry"}
# print(type(myset))



#thisset = {"apple", "banana", "cherry"}

#for x in thisset:
#  print(x)


#thisset = {"apple", "banana", "cherry"}

#print("banana" in thisset)


#thisset = {"apple", "banana", "cherry"}
#print("seg" not in thisset)



# thisset = {"apple", "banana", "cherry"}
# thisset.add("orange")
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# tropical = {"pineapple", "mango", "papaya"}

# thisset.update(tropical)
# print(thisset)



# thisset = {"apple", "banana", "cherry"}
# thisset.remove("banana")
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# thisset.pop()
# print(thisset)


# thisset = {"apple", "banana", "cherry"}
# thisset.clear()
# print(thisset)

# thisset = {"apple", "banana", "cherry"}
# del thisset
# print(thisset)


# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1.union(set2)
# print(set3)


# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1.union(set2, set3, set4)
# print(myset)


# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple", "banana"}
# set3 = set1.intersection(set2)
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set3 = set1.difference(set2)
# print(set3)

# x = frozenset({"apple", "banana", "cherry"})
# print(x)
# print(type(x))




#set = {10, 20, 30, 40}
#print(set)

#nums = [1, 2, 2, 3, 3, 4, 4, 5]
#print(set(nums))

#s = {5, 8, 2, 9, 1, 7}
#print(len(s))


#s = {"apple", "banana", "orange"}
#print("banana" in s)
#print("grape" in s)

#s = {10, 20, 30}
#s.add(40)
#s.remove(20)
#print(s)


#a = {1, 2, 3}
#b = {3, 4, 5}
#c = a.union(b)
#print(c)


#a = {1, 2, 3, 4}
#b = {3, 4, 5, 6}
#result = a.intersection(b)
#print(result)


#s = {"python", "java", "go", "c++"}
#for element in s:
#    print(element)


#s = {4, 9, 1, 7, 3}
#a = 0
#for element in s:
#    a += element
#print(a)


#a = {1, 2, 3, 4, 5, 6, 7, 8}
#for b in a:
 #   if b % 2 == 0:
 #       print(b)


#s = {"red", "blue", "green", "yellow"}
#a_count = 0
#for item in s:
#    a_count += 1
#print("Количество элементов:", a_count)


#nums = [1, 2, 2, 3, 4, 4, 5, 5, 6]
#unique_set = set()
#for num in nums:
#    unique_set.add(num)
#print(unique_set)



#s = {12, 5, 23, 1, 18}
#nums = 0
#for num in s:
#    if nums <= num:
#        nums = num
#print(nums)


a = {1, 2, 3}
b = {1, 2, 3, 4, 5}
if a.intersection(b):
    print("True")
else:
    print("False")