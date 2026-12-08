def calculator():
  print("Доступные операции: +, -, *, /, ** (степень)")
  print("Для выхода введите 'q' вместо операции.\n")

  while True:
    op = input("Введите операцию (+, -, *, /, **) или 'q': ").strip()
    if op.lower() == "q":
      print("Выход из калькулятора.")
      break

    if op not in ("+", "-", "*", "/", "**"):
      print("Ошибка: неизвестная операция. Попробуйте снова.\n")
      continue

    try:
      num1 = float(input("Введите первое число: "))
      num2 = float(input("Введите второе число: "))
    except ValueError:
      print("Ошибка: нужно вводить только числа.\n")
      continue

    if op == "+":
      result = num1 + num2
    elif op == "-":
      result = num1 - num2
    elif op == "*":
      result = num1 * num2
    elif op == "/":
      if num2 == 0:
        print("Ошибка: деление на ноль невозможно.\n")
        continue
      result = num1 / num2
    elif op == "**":
      result = num1**num2

    if result.is_integer():
      result = int(result)

    print(f"Результат: {result}\n")


if __name__ == "__main__":
  calculator()