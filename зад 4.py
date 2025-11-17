print("Вы поедете на бал?")
answer = input("Ответ: ")
answer_lower = answer.lower()
if answer_lower != "да" and answer_lower != "нет":
    print("Верно")
else:
    print("Неверно")