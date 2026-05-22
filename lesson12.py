#text = "Lorem Ipsum is simply dummy text of the printing and typesetting"
#a = len(text)
#print(a)

#name = "Ruslan"
#age = 50
#a = 18
#b = 35
#c = age >= a and age <= b
#print(c)

#card = "оплата картой"
#qrcode = "оплата по qrcode"
#null = "нет денег"
#a = card or qrcode
#print(a)


#a = 10
#b = 13
#if a>b
#print("правильно")
#else
#print("неправильно")

#card = "оплата картой"
#qrcode = "оплата по qrocde"
#flat = "оплата наличными"
#if card and qrcode
#print("ооба акчанысы толонуз")
#elif flat
#print("ооба наличка деле толой берсениз болот")
#else
#print("сизде акча жетишпей")

#password = "123456789"
#if len(password) <= 8:
#    print("пароль должен быть не больше 8 символов")
#else:
 #   print("да,ваш пароль корректный")

#password = input("Введите пароль:")
#password = "01386"
#if len(password) >= 5:
#    print("Пароль должен быть не больше 5 символов")
#else:
 #   print("Да,пароль верен")

 password = input("Введите пароль для регистрации")
 confirm_password = input("Подтвердите пароль")
 if password <= 8:
    print("Пароли должны совпадать")
    else:
    print("Да ваш пароль корректный")
    a = 12345678 and 