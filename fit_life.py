# Проект FitLife - MVP версия 1.0
import sys 

sys.stdin.reconfigure(encoding='utf-8') 

sys.stdout.reconfigure(encoding='utf-8')

# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
# TODO: Спроси возраст и сохрани в переменную user_age (не забудь преобразовать в число)
user_name = input("Ваше имя ")
user_age = int(input("Ваш возраст "))
# 2. Сбор данных
# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
# TODO: Запроси рост (в метрах, например 1.75) и сохрани в user_height (тип float)
user_weight = float(input("Ваш вес в кг: "))
user_height = float(input("Ваш рост в метрах: "))

# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Рассчитай bmi (Индекс массы тела)
user_bmi = user_weight / (user_height**2)
round_bmi = round(user_bmi, 1)
# Подсчет воды: вес * 30 мл
# TODO: Рассчитай water_needed
water_needed = (user_weight * 30) / 1000

# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие, например: "Привет, Иван!"
# TODO: Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print(f'Здравствуйте, {user_name}!')
print(f'Отчёт для пользователя: {user_name}')
print(f'Возраст: {user_age}')
print(f'Твой Индекс Массы Тела: {round_bmi}')
print(f'Рекомендуемая норма воды: {round(water_needed, 2)} л. в день')
print()
print("Расчет окончен. Будьте здоровы!")
