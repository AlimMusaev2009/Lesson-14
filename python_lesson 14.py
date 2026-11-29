# ==========================================
# Задача 1: Создать list из 10 чисел
# ==========================================
print("--- Задача 1 ---")
nums = list(range(1, 11))
print("Исходный список:", nums)

even_nums = [x for x in nums if x % 2 == 0]
print("Четные числа:", even_nums)
print()


# ==========================================
# Задача 2: Создать dict «товар → цена»
# ==========================================
print("--- Задача 2 ---")
user = {
    "яблоко": 50,
    "банан": 30,
    "апельсин": 80
}

user["груша"] = 60
user["яблоко"] = 55

for product, price in user.items():
    print(f"Товар: {product}, Цена: {price}")
print()


# ==========================================
# Задача 3: Создать set из списка с дублями
# ==========================================
print("--- Задача 3 ---")
list_with_duplicates = [1, 2, 2, 3, 4, 4, 4, 5]
tags = set(list_with_duplicates)

print("Список с дублями:", list_with_duplicates)
print("Set (дубли удалены):", tags)

check_element = 3
if check_element in tags:
    print(f"Элемент {check_element} есть во множестве.")
else:
    print(f"Элемента {check_element} нет во множестве.")
print()


# ==========================================
# Задача 4: Создать tuple координат
# ==========================================
print("--- Задача 4 ---")
point = (10.5, 20.7)
print("Координаты:", point)

try:
    point[0] = 15.0
except TypeError as e:
    print("Ошибка при изменении кортежа (это нормально):", e)
print()


# ==========================================
# Задача 5: Сравнить цикл for и comprehension
# ==========================================
print("--- Задача 5 ---")

squares_for = []
for x in range(1, 6):
    squares_for.append(x ** 2)

squares_comp = [x ** 2 for x in range(1, 6)]

print("Квадраты через for:", squares_for)
print("Квадраты через comprehension:", squares_comp)
print()


# ==========================================
# Проверка для сдачи
# ==========================================
print("--- Проверка ---")

assert isinstance(nums, list), "nums должен быть list"
assert isinstance(user, dict), "user должен быть dict"
assert isinstance(tags, set), "tags должен быть set"
assert isinstance(point, tuple), "point должен быть tuple"

print("OK")
