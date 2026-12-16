import random
import time
import matplotlib.pyplot as plt


# 01. Реализация алгоритма линейного поиска (К1 — 2 балла)
def linear_search(arr, target):
    """
    Принимает список arr и искомый элемент target.
    Возвращает индекс первого вхождения или -1, если элемент не найден.
    """
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1


# 03. Тестирование на списке из 100 случайных чисел (К3 — 1 балл)
random.seed(42)  # Фиксируем генератор для воспроизводимости результатов
random_list = [random.randint(1, 200) for _ in range(100)]

# Выбираем значения для поиска: существующие (первое, из середины, последнее) и отсутствующее
test_targets = [
    random_list[0],    # Первый элемент списка
    random_list[50],   # Элемент из середины списка
    random_list[-1],   # Последний элемент списка
    999                # Элемент, которого точно нет в списке
]

print("=== Результаты поиска в списке из 100 элементов ===")
for target in test_targets:
    idx = linear_search(random_list, target)
    if idx != -1:
        print(f"Элемент {target} найден по индексу: {idx}")
    else:
        print(f"Элемент {target} не найден (результат: {idx})")


# 04. Сравнение времени выполнения и построение графика (К4 — 2 балла)
sizes = [10, 100, 1000, 10000, 50000, 100000]
execution_times = []
iterations = 1000  # Повторяем поиск 1000 раз для точности замера

for size in sizes:
    test_data = list(range(size))
    # Ищем отсутствующий элемент (-1), чтобы замерить худший случай (проход по всему списку)
    start_time = time.perf_counter()
    for _ in range(iterations):
        linear_search(test_data, -1)
    end_time = time.perf_counter()

    # Среднее время одного поиска в миллисекундах
    avg_time_ms = ((end_time - start_time) / iterations) * 1000
    execution_times.append(avg_time_ms)

print("\n=== Замеры времени выполнения (худший случай) ===")
for size, t in zip(sizes, execution_times):
    print(f"Размер списка: {size:<7} | Среднее время: {t:.6f} мс")

# Построение и сохранение графика
plt.figure(figsize=(10, 6))
plt.plot(sizes, execution_times, marker='o', linestyle='-', color='#2b5c8f', linewidth=2)
plt.title('Зависимость времени выполнения линейного поиска от размера списка', fontsize=13)
plt.xlabel('Размер списка (количество элементов, N)', fontsize=11)
plt.ylabel('Среднее время выполнения (мс)', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()

# Сохраняем график в файл (удобно приложить в Git-репозиторий)
plt.savefig('linear_search_complexity.png', dpi=150)
plt.show()
