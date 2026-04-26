"""
Задание 1: Найди все номера групп
"""
import re

text = "В группе ПИН-231 учатся 19 студентов. В группе ПИН-232 — 22 студента."
pattern = r'ПИН-\d{3}'
matches = re.findall(pattern, text)

print("=" * 50)
print("ЗАДАНИЕ 1: Найди все номера групп")
print("=" * 50)
print(f"Текст: {text}")
print(f"Найденные группы: {matches}")