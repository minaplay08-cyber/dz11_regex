"""
Задание 2: Проверь телефон
"""
import re

print("=" * 50)
print("ЗАДАНИЕ 2: Проверка телефона")
print("=" * 50)

phone = input("Введите номер телефона (+7-999-123-45-67): ").strip()
pattern = r'^\+7-\d{3}-\d{3}-\d{2}-\d{2}$'

if re.match(pattern, phone):
    print("✅ Номер корректен!")
else:
    print("❌ Неверный формат!")