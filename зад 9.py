if input("Собака короткошерстной породы? ").strip().lower() == "да":
    if input("Рост собаки менее 50 см? ").strip().lower() == "да":
        if input("У собаки короткий хвост? ").strip().lower() == "да":
            print("английский бульдог")
        elif input("У собаки длинные уши? ").strip().lower() == "да":
            print("гончая")
        elif input("У собаки короткое тело? ").strip().lower() == "да":
            print("мопс")
        else:
            print("чихуахуа")
    else:
        if input("Собака весит более 50 кг? ").strip().lower() == "да":
            print("датский дог")
        elif input("У собаки доброжелательный характер? ").strip().lower() == "да":
            print("кокер-спаниэль")
        else:
            print("фоксаунд")
else:
    if input("Рост собаки менее 50 см? ").strip().lower() == "да":
        if input("У собаки длинные уши? ").strip().lower() == "да":
            print("большой вандейский гриффон")
        else:
            print("ирландский сеттер")
    else:
        if input("У собаки рост менее 70 см? ").strip().lower() == "да":
            if input("Окрас рыжий с белыми отметинами? ").strip().lower() == "да":
                print("колли")
            else:
                print("сенбернар")
        else:
            if input("Белоснежный окрас? ").strip().lower() == "да":
                print("ирландский волкодав")
            else:
                print("ньюфаундленд")