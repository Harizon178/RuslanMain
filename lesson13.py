#name = "Ruslan"
#age = 15
#document_type = "Паспорт"
#type = "Студент"


#name_of_app = "Test APP"
#register_age = 18
#register_doc_type = "Паспорт"
#register_type = "Студент"


#if age < register_age: 
 #   print("Вам нет 18 лет")
#elif register_doc_type != document_type:
  #  print(f"Мы требуем {register_doc_type} для регистрации")
#elif register_type != type:
 #   print("Мы принимаем только студентов")
#else:
 #   print("Успешно")


#name = "Muslim"
#age = 23
#document_type = "Паспорт"
#type = "Обслуживающий персонал"


#name_of_app = "Test APP"
#register_age = 21
#register_doc_type = "Паспорт"
#register_type = "Обслуживающий персонал"


#if age < register_age:
 #   print("Для получения кредита, вы должны быть старше 21 лет")
#elif register_doc_type != document_type:
 #   print(f"Нам необходимо иметь {register_doc_type} для регистрации вашей личности")
#elif register_type != type:
 #   print("к сожалению вы должны иметь историю доходов чтобы получить кредит")
#else:
 #   print("успешно, ожидайте ответа")


#a = int(input("Выведи число:"))
#b = 0
#if a > b:
#    print("положительное")
#elif a < b:
 #   print("Отрицательное:")
#else:
 #   print("Ноль")


#a = int(input("Сколько вам лет?"))
#b = 18
#c = 60
#if a < b:
#    print("Ребенок")
#elif a >= b and a <= c:
 #   print("Взрослый")
#else:
#    print("Пенсионер")


#a = int(input("Введите балл:"))
#b = 90
#c = 70
#d = 60
#if a > b:
 #   print("Отлично!")
#elif a > c:
 #   print("Хорошо")
#elif a > d:
 #   print("Удовлетворительно")
#else:
 #   print("Не сдал")


#a = int(input("Введите число"))
#if a % 2 == 0:
#    print("Четное")
#else:
#    print("Нечетное")


#a = input("Введите логин:")
#if len(a) == 0:
#    print("Логин пустой")
#elif len(a) < 5:
#    print("Логин слишком короткий")
#else:
#    print("Логин принят")


#a = int(input("Введите час:"))
#if 22 <= a <= 23 or 0 <= a <= 5:
#  print("Ночь")
#elif 6 <= a <= 11:
#  print("Утро")
#elif 12 <= a <= 17:
#  print("День")
#else:
#  print("Вечер")


a = input("Спросите сумму покупки")
if a =="":
  print("Сумма покупки не может быть пустой")
elif type(a) == int:
  print("Сумма покупки должен быть Интежер")
elif type(a) != str:
  print("Сумма покупки: {int(a)} {type(int(a))")
elif int(a) >= 5000:
  print(f"Скидка 20%")
elif int(a) < 2000 and int(a) > 4999:
  print(f"скидка 10%")
else:
  print("Скидки нет")

