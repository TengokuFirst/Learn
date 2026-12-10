def show_all():
    for key, value in tovars.items():
        print(key, ":", value)

def add_tovar():
    while True:
        tov = input("Введите товар из списка: ")
        if tov in tovars:
            korzina[tov] = tovars[tov]
            print("Добавлено:", tov)
        else:
            print("Товар отсутствует.")
        ex = int(input("1-дальше 0-выход "))
        if ex == 0:
            print("Выход")
            break

def remoce_tovar():
    while True:
        tov = input("Введите товар для удаления: ")
        if tov in korzina:
            del korzina[tov]
            print("Удалено:", tov)
        else:
           print("Такого товара нет в корзине.")
        ex = int(input("1-дальше 0-выход "))
        if ex == 0:
            print("Выход")
            break
def summ():
    sm = 0
    for value in korzina.values():
      sm += value
    print(sm)

# ----------------------------------------

login = input("Создайте почту: \n")
do = False
po = False
posle = False

if "@" in login and "." in login:
  if login.index("@") >= 3:
    do = True
  if login.rindex(".") - login.index("@") - 1 >= 3:
    po = True
  if len(login) - login.rindex(".") - 1 >= 3:
    posle = True

password = input("\n \nСоздайте пароль(от 8 символов):\nЧтобы пароль был надёжным он должен содержать в себе символы(!@#$%^&*()_+-=[]{}|;':\",./<>?)\nПароль должен содержать верхний и нижний регистр\n ")

has_upper = password != password.lower()  
has_lower = password != password.upper()  
has_digit = False                         
has_special = False                       

special_chars = "!@#$%^&*()_+-=[]{}|;':\",./<>?"

for char in password:
    if char.isdigit():
        has_digit = True
    elif char in special_chars:
        has_special = True

if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print("хороший пароль")



# -----------------------------------------

    tovars = {
        "Айфон": 15000,
        "хаешка": 32000,
        "пульт от ядерки": 16000,
        "Термитная бомба": 103000
    }
    show_all()
    korzina = {}
    while True:
        variant = input("1-добавить товар.\n2-удалить товар из корзины. \n3-вывод всех товаров.\n4-сумма.\n5-выход: ")
        if variant == "1":
          add_tovar()
        elif variant == "2":
          remoce_tovar()
        elif variant == "3":
          show_all()
        elif variant == "4":
           summ()
        elif variant == "5":
           print("Выход")
           break


else:
    print("Пароль не соответствует ")


# добавление в карзину товара
# удаление товара из карзины
# вывод всех товаров из карзины
# Каждое действие должно быть реализовано в отдельной функции.


