#def check_age(age):
#    if age > 18:
#        print("Взрослый")
 #   else:
 #       print("Ребенок")
#
#check_age(19)
#check_age(0)


#def grade(score):
 #   if score == 5:
#        print("отлично")
#    else:
 #       print("хорошо")
#grade(4)


#def compare(a, b):
#    if a > b:
#        print(a)
#    else:
#        print(b)
#compare(40, 10)


#def password_check(password):
#    if len(password) > 8:
 #       print("правильно")
 #   else:
 #       print("неправильно")
#password_check(1235969696)


#def temperature_check(temp):
#    if temp < 18:
#        print("Холодно")
#    else:
#        print("Тепло")
#temperature_check(20)


#def number_type(n):
#    if n % 2 == 0:
 #       print("четное")
 #   else:
 #       print("нечетное")
#number_type(10)



#def show_balance(a):
#    print(f"Ваш текущий баланс: {a} сомов")
#balance = 1000
#show_balance(balance)


#def withdraw ():
#    balance = 1000
#    money = int(input("Сколько снять:"))
#    if money <= balance:
#        balance = - money
#        print("Снято:", money, "Осталосьб balance")
#    else:
#        print("Недостаточно денег")
#withdraw()


#def deposit():
#    balance = 1000
#    money = int(input("Сколько хотите пополнить:"))
#    if money <= balance:
#        balance = balance + money
#        print("Добавлено:", money "Общий баланс:" , balance)
#    else:
#        print("Недостаточно денег")
#deposit()    


#def show_balance(balance):
#    return f"Ваш баланс: {balance} руб."

#def withdraw(balance):
#    amount = int(input("Сколько снять? "))
#    if amount > balance:
 #       print("Недостаточно средств")
#        return balance
 #   else:
 #       balance -= amount
 #       print(f"Вы сняли {amount} руб. Остаток: {balance} руб.")
 #       return balance
#
#def deposit(balance):
#    amount = int(input("Сколько внести? "))
#    if amount <= 0:
#       return balance
 #   else:
 #       balance += amount
 #       print(f"Вы внесли {amount} руб. Баланс: {balance} руб.")
 #       return balance
#
#def bankomat():
 #   balance = 1000  # начальный баланс
 #   while True:
 #       print("\n1 — Показать баланс\n2 — Снять деньги\n3 — Внести деньги\n4 — Выйти")
 #       a = int(input("Выберите функцию: "))
 #       
 #       if a == 1:
 #           print(show_balance(balance))
 #       elif a == 2:
 #           balance = withdraw(balance)
 #       elif a == 3:
 #           balance = deposit(balance)
 #       elif a == 4:
 #           print("До свидания")
 #           break
 #       else:
 #           print("Неверный выбор, попробуйте снова")

#bankomat()


