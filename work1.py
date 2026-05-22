 name = "Руслан"
 age = 23
 document_type = "Паспорт"
 type = "Студент"


 name_of_app = "Test APP"
 register_age = 21
 register_doc_type = "Паспорт"
 register_type = "Обслуживающий персонал"


 if age < register_age:
    print("Для получения кредита, вы должны быть старше 21 лет")
 elif register_doc_type != document_type:
    print(f"Нам необходимо иметь {register_doc_type} для регистрации вашей личности")
 elif register_type != type:
    print("к сожалению вы должны иметь историю доходов чтобы получить кредит")
 else:
    print("успешно, ожидайте ответа")
