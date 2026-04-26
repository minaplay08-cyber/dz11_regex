"""
Задание 3: Замени мат
"""
import re

text = "Это плохое слово, и это тоже плохое"
result = re.sub(r'плохое', '[ЦЕНЗУРА]', text)

print("=" * 50)
print("ЗАДАНИЕ 3: Замени мат")
print("=" * 50)
print(f"До: {text}")
print(f"После: {result}")