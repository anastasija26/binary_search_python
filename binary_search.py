import random
import time
import matplotlib.pyplot as plt

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# 1) Список из 100 случайных чисел
test_list = sorted(random.sample(range(1001), 100))
print("Список (первые 10 элементов):", test_list[:10])
print("Список (последние 5 элементов):", test_list[-5:])
print()

# 2) Поиск нескольких значений
targets = [8, 468, 999, -1, test_list[0], test_list[50], test_list[-1]]

print("Результаты бинарного поиска:")
for target in targets:
    result = binary_search(test_list, target)
    print(f"binary_search(test_list, {target}) = {result}")

print()

# 3) Сравнение времени на одинаковых списках
sizes = [1000, 5000, 10000, 50000, 100000]
binary_times = []
linear_times = []

for size in sizes:
    arr = sorted(random.sample(range(size * 2), size))
    target = arr[size // 2]   # одна и та же цель для обоих алгоритмов

    repeats = 200

    start = time.perf_counter()
    for _ in range(repeats):
        binary_search(arr, target)
    binary_times.append((time.perf_counter() - start) / repeats)

    start = time.perf_counter()
    for _ in range(repeats):
        linear_search(arr, target)
    linear_times.append((time.perf_counter() - start) / repeats)

print("Сравнение времени выполнения:")
print(f"{'Размер':>10} {'Binary (с)':>15} {'Linear (с)':>15}")
for size, b_time, l_time in zip(sizes, binary_times, linear_times):
    print(f"{size:>10} {b_time:>15.8f} {l_time:>15.8f}")

# График
plt.figure(figsize=(10, 6))
plt.plot(sizes, binary_times, 'b-o', label='Бинарный поиск O(log n)')
plt.plot(sizes, linear_times, 'r-s', label='Линейный поиск O(n)')
plt.xlabel('Размер списка')
plt.ylabel('Время (сек)')
plt.title('Сравнение времени выполнения поисков')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('search_comparison.png', dpi=200)
plt.show()