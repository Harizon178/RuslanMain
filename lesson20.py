#numbers = [12, 5, 7, 30, 18, 25]
#max = numbers[0]
#for num in numbers:
#    if num > max:
#        max = num
#print(max)


numbers = [10, 5, 8, 20, 15]
max1 = numbers[0]
max2 = numbers[0]

for num in numbers:
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2 and num != max1:
        max2 = num
print(max2)  