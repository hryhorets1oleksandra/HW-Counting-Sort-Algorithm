# 🧮 Тема: Counting Algorithm (Алгоритм підрахунку)

# -------------------------------------------------------
# 📘 Приклад 1. Базова реалізація алгоритму підрахунку
# -------------------------------------------------------

def counting_sort(arr):
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    sorted_arr = []
    for i in range(len(count)):
        sorted_arr.extend([i] * count[i])
    return sorted_arr

arr = [4, 2, 2, 8, 3, 3, 1]
print("Вихідний масив:", arr)
print("Відсортований масив:", counting_sort(arr))


# -------------------------------------------------------
# 🧩 Завдання 1.
# Реалізуйте функцію counting_sort(arr), яка сортує числа від 0 до 9.
# Перевірте її на списку [9, 4, 1, 7, 9, 1, 2, 0, 5].
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

def counting_sort_custom(arr):
    count = [0] * 10
    for num in arr:
        count[num] += 1
    sorted_arr = []
    for i in range(10):
        sorted_arr.extend([i] * count[i])
    return sorted_arr

print(counting_sort_custom([9, 4, 1, 7, 9, 1, 2, 0, 5]))

# приклад виклику
# print(counting_sort_custom([9, 4, 1, 7, 9, 1, 2, 0, 5]))


# -------------------------------------------------------
# 🧩 Завдання 2.
# Підрахуйте, скільки разів кожне число зустрічається у списку [3, 1, 4, 1, 2, 2, 2, 5].
# Виведіть словник у форматі {число: кількість}.
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

arr = [3, 1, 4, 1, 2, 2, 2, 5]
counts = {}
for num in arr:
    counts[num] = counts.get(num, 0) + 1
print(counts)



# -------------------------------------------------------
# 🧩 Завдання 3.
# Напишіть функцію count_letters(text), яка підраховує кількість кожної літери у рядку.
# Наприклад: "banana" → {'b': 1, 'a': 3, 'n': 2}.
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

def count_letters(text):
    result = {}
    for ch in text:
        result[ch] = result.get(ch, 0) + 1
    return result

print(count_letters("banana"))
# приклад виклику
# print(count_letters("banana"))


# -------------------------------------------------------
# 🧩 Завдання 4.
# Реалізуйте алгоритм підрахунку для від’ємних і додатних чисел.
# Підказка: змістіть індекси так, щоб мінімальне число мало індекс 0.
# Наприклад: [-5, -2, -2, 0, 3, 3, 1]
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

def counting_sort_with_negatives(arr):
    min_val = min(arr)
    max_val = max(arr)
    shift = -min_val
    count = [0] * (max_val - min_val + 1)
    for num in arr:
        count[num + shift] += 1
    sorted_arr = []
    for i in range(len(count)):
        sorted_arr.extend([i - shift] * count[i])
    return sorted_arr

print(counting_sort_with_negatives([-5, -2, -2, 0, 3, 3, 1]))

# приклад виклику
# print(counting_sort_with_negatives([-5, -2, -2, 0, 3, 3, 1]))


# -------------------------------------------------------
# 🧩 Завдання 5.
# Використайте Counting Algorithm для сортування оцінок студентів (0–12).
# Вхідні дані: [12, 8, 10, 12, 5, 7, 8, 9]
# Виведіть відсортований список.
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

grades = [12, 8, 10, 12, 5, 7, 8, 9]
count = [0] * 13
for g in grades:
    count[g] += 1
sorted_grades = []
for i in range(13):
    sorted_grades.extend([i] * count[i])
print(sorted_grades)



# -------------------------------------------------------
# 🧩 Завдання 6.
# Напишіть функцію, яка повертає найчастіше число у списку.
# Наприклад: [4, 1, 2, 2, 3, 4, 4] → 4
# Місце для коду ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

def most_frequent_number(arr):
    counts = {}
    for num in arr:
        counts[num] = counts.get(num, 0) + 1
    return max(counts, key=counts.get)

print(most_frequent_number([4, 1, 2, 2, 3, 4, 4]))
# приклад виклику
# print(most_frequent_number([4, 1, 2, 2, 3, 4, 4]))