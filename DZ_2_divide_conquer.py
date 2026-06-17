import random

def find_max_divide(arr, start=0, end=None):  
    if not arr:
        return None
    if end is None:
        end = len(arr) - 1    
    if start > end:
        return None   
    if start == end:
        return arr[start]
    
    mid = (start + end) // 2    
    max_left = find_max_divide(arr, start, mid)
    max_right = find_max_divide(arr, mid + 1, end)    
    return max_left if max_left > max_right else max_right


my_list = []
for i in range(10):
    my_list.append(random.randint(1,100))
max_element = find_max_divide(my_list)
print(f"Максимальный элемент в списке {my_list} — это {max_element}")

# Временная сложность: O(n). Каждый элемент сравнивается ровно один раз
#  в процессе рекурсивного спуска и подъёма.

# Пространственная сложность: O(logn) из‑за глубины рекурсии 
# (массив делится пополам на каждом уровне).