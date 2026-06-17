import time
import random
import matplotlib.pyplot as plt

def quick_sort(arr):
    arr = arr.copy()
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def insertion_sort(arr):    
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1        
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr 
# --- Анализ производительности ---
sizes = [10, 100, 1000] # Длины списков для анализа
quick_times = []
insertion_times = []
for size in sizes:
    # Генерируем случайный список для каждого размера
    data = [random.randint(0, 10000) for _ in range(size)]

     # Измеряем время для быстрой сортировки
    start_time = time.time()
    quick_sort(data)
    quick_times.append(time.time() - start_time)

    # Измеряем время для сортировки вставками
    start_time = time.time()
    insertion_sort(data)
    insertion_times.append(time.time() - start_time) 

print("Результаты замеров времени:")
for i, size in enumerate(sizes):
    print(f"Размер {size}: быстрая сортировка = {quick_times[i]:.6f}, вставками = {insertion_times[i]:.6f}")  

# --- график результатов ---
plt.figure(figsize=(10, 6))
plt.plot(sizes, insertion_times, marker='o', label='Сортировка вставками (Insertion Sort)')
plt.plot(sizes, quick_times, marker='o', label='Быстрая сортировка (QuickSort)')
plt.xlabel('Размер списка (n)')
plt.ylabel('Время выполнения (секунды)')
plt.title('Сравнение времени выполнения алгоритмов сортировки')
plt.legend()
plt.grid(True,alpha=0.3)
fig = plt.gcf()
text_str = """
Сложность алгоритмов:
*   **Сортировка вставками:**
    *   Лучшая: O(n)
    *   Средняя/Худшая: O(n²)
*   **Быстрая сортировка:**
    *   Лучшая/Средняя: O(n log n)
    *   Худшая: O(n²)
"""
plt.text(212, 0.020, text_str, 
         fontsize=11, family='monospace', 
         ha='left', va='top',
         bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', edgecolor='gray', alpha=0.8))
plt.xlim(0, max(sizes)*1.1) 
plt.show()