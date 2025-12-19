x = [1, -2, 3, 6, -7, 20, -20, 9, 0, -1]
analyze_list(x)
print("-----------------------------------")
#№5
def qwe(n):
    unique = list(set(n)) # сет удаляет автоматически повтаряющиеся элементы списка
    print(unique)
n = [1, 2, 2, 3, 3, 3]
qwe(n) # [1, 2, 3]
print("-----------------------------------")
#№6
def a(text):
    s = text.split() # разбиваем на слова
    w = len(s) # количество слов
    x = 0
    for char in text:
        if char != ' ':  # если не пробел
            x += 1
    print(f"Слов: {w}, Букв: {x}")
a("Привет я саша")
a("Я учусь айти топ")
print("-----------------------------------")
#№7
def check_password(passw):
    errors = []
    if len(passw) < 8:
        errors.append("Мало символов")
    if not any(c.isdigit() for c in passw):
        errors.append("Нет цифры")
    if not any(c.isupper() for c in passw):
        errors.append("Нет большой буквы")
    if not any(c.islower() for c in passw):
        errors.append("Нет маленькой буквы")
    if not any(c in "!@#$%^&*" for c in passw):
        errors.append("Нет спецсимвола")
    return len(errors) == 0, errors
print(check_password("Pass123!"))  # True, []
print(check_password("abc"))  # False, [много ошибок]
print("-----------------------------------")
#№8
def time_converter(time_str, from_format, to_format):
    if from_format == to_format:
        return time_str
    if from_format == "12h":
        time, period = time_str.split()
        hours, minutes = map(int, time.split(":"))
        if period == "PM" and hours != 12:
            hours += 12
        elif period == "AM" and hours == 12:
            hours = 0
        return f"{hours:02d}:{minutes:02d}"
    else:  # из 24h в 12h
        hours, minutes = map(int, time_str.split(":"))
        if hours == 0:
            return f"12:{minutes:02d} AM"
        elif hours < 12:
            return f"{hours}:{minutes:02d} AM"
        elif hours == 12:
            return f"12:{minutes:02d} PM"
        else:
            return f"{hours - 12}:{minutes:02d} PM"
print(time_converter("03:45 PM", "12h", "24h"))  # 15:45
print(time_converter("15:45", "24h", "12h"))  # 03:45 PM
