import random

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

unsorted_array = []
for i in range (10):
    unsorted_array.append(random.randint(1,100))
print(unsorted_array)
sorted_array = quick_sort(unsorted_array)
print(f" Отсартированый список", [sorted_array])

# Временная сложность: O(n log n) в среднем случае, где n — количество 
# элементов в массиве. O(n2) в худшем случае, если массив уже отсортирован 
# или если опорный элемент выбран неудачно

# Пространственная сложность: O(log n) в среднем случае (глубина рекурсии)