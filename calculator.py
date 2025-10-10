class Calculator:

    def add(a, b):
        return a + b

    def subtract(a, b):
        return a - b

    def multiply(a, b):
        return a * b

    def divide(a, b):
        if b != 0:
            return a / b
        else:
            print("Ошибка деления на ноль!")
            return None

    def main():
        while True:
            try:
                num1 = float(input("Введите первое число: "))
                operator = input("Выберите операцию (+, -, *, /): ")
                num2 = float(input("Введите второе число: "))

                if operator == '+':
                    result = add(num1, num2)
                elif operator == '-':
                    result = subtract(num1, num2)
                elif operator == '*':
                    result = multiply(num1, num2)
                elif operator == '/':
                    result = divide(num1, num2)
                else:
                    print("Неправильная операция")
                    continue

                if result is not None:
                    print(f"Результат: {result}")

            except ValueError:
                print("Некорректный ввод числа.")

            again = input("Продолжить расчеты? (y/n): ").strip().lower()
            if again != 'y':
                break

    if __name__ == "__main__":
        main()
