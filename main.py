"""
ДЗ 11: Регулярные выражения
"""
import re


def task1():
    """Задание 1: Найди все номера групп"""
    text = "В группе ПИН-231 учатся 19 студентов. В группе ПИН-232 — 22 студента."
    pattern = r'ПИН-\d{3}'
    matches = re.findall(pattern, text)
    print("=" * 50)
    print("ЗАДАНИЕ 1: Номера групп")
    print("=" * 50)
    print(f"Текст: {text}")
    print(f"Найденные группы: {matches}")


def task2():
    """Задание 2: Проверь телефон"""
    print("\n" + "=" * 50)
    print("ЗАДАНИЕ 2: Проверка телефона")
    print("=" * 50)
    phone = input("Введите ��омер телефона (+7-999-123-45-67): ").strip()
    pattern = r'^\+7-\d{3}-\d{3}-\d{2}-\d{2}$'
    if re.match(pattern, phone):
        print("✅ Номер корректен!")
    else:
        print("❌ Неверный формат!")


def task3():
    """Задание 3: Замени мат"""
    print("\n" + "=" * 50)
    print("ЗАДАНИЕ 3: Замена слов")
    print("=" * 50)
    text = "Это плохое слово, и это тоже плохое"
    result = re.sub(r'плохое', '[ЦЕНЗУРА]', text)
    print(f"До: {text}")
    print(f"После: {result}")


def main():
    print("ДЗ 11: Регулярные выражения")
    task1()
    task2()
    task3()


if __name__ == "__main__":
    main()