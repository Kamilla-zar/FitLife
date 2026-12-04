# Проект FitLife - MVP версия 1.0

# 1. Знакомство
user_name = input("Ваше имя: ")
user_age = int(input("Ваш возраст: "))

# 2. Сбор данных
user_weight = float(input("Ваш вес в кг: "))
user_height = float(input("Ваш рост в метрах: "))

# 3. Логика расчётов
# Формула ИМТ: вес разделить на (рост в квадрате)
user_bmi = user_weight / (user_height ** 2)
round_bmi = round(user_bmi, 1)

# Подсчёт воды: вес * 30 мл
water_needed = (user_weight * 30) / 1000

# 4. Вывод красивого результата
print(f'Здравствуйте, {user_name}!')
print(f'Возраст: {user_age}')
print(f'Ваш ИМТ: {round_bmi}')
print(f'Рекомендуемая норма воды: {round(water_needed, 2)} л. в день')
print()
print("Расчет окончен. Будьте здоровы!")
