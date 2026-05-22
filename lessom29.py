#def add(a, b):
#    return a + b
#
#result = add(2, 3)
#print(result)


#def temperature():
 #   print("Градус 22")
#
#
#def alice():
#    while True:
#        a = int(input("Выберите функцию:"))
 #       if a == 1:
 #        else:
  #          print("Неуспешно")

#alice()



#def temperature(temp):
#    return temp

#def light_on(command):
##    return command

#def dooor_on(command):
 #   return command


#def alice():
 #   while True:
  #      a = int(input("Выберите функцию:"))
 #       if a == 1:
      #      b = temperature(22)
      #      print("Температура в доме:", b)
  #      elif a == 3:
       #     h = light_on("Cвет отключен")
       #     print(h)
  #      elif a == 4:
          #  d = dooor_on("Дверь открылся")
          #  print(d)
  #      else:
    #        break
#alice()



#def sum_all(*args):
#    return sum(args)
#print(sum_all(1, 2, 3))       
#print(sum_all(10, -5, 2.5))   
#print(sum_all())


#def max_value(*args):
 #   if not args:
 #       return None
 #   return max(args)


#print(max_value(1, 5, 3, 9, 2))
#print(max_value(-10, -5, -3))
#print(max_value(7.5, 7.6, 7.4))
#print(max_value())


#def average(*args):
 #   return sum(args) / len(args)
#print(average(1, 2, 3, 4))


#def find_min(*args):  
#    for num in args:
#        if num < a:
#            a = num
#   print(a)
#find_min(5, 2, 9, 1)


#def profile(**kwargs):
#    for key, value in kwargs.items():
#        print(key, value)
#profile(name="Ruslan", age=23)


#def profile(**kwargs):
#    for key, value in kwargs.items():
#        print(value)
#profile(name="Ruslan", age=23)


#def longest_value(**kwargs):
#    longest = 0
#    long = None
#    for key, value in kwargs.items():
#        if len(value) > longest:
#            long = key
#    print(long)
#longest_value(name="ali", city="bishkek", job="developer",)


#def update_values(**kwargs):
#    number = {}
#    for key, value in kwargs.items():
#        if type(value) is int:
#            number = key, value
#    print(number)
#update_values(a=5,b=10,c="Sanjarbek,f=15")


#def max_key(**kwargs):
#    num = 0
#    for key, value in kwargs.items():
#        if value > num:
#            num = value
#    print(num)
#max_key(a=10,b=25,c=7)


