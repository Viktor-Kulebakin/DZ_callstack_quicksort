def fibonacci(n):    
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
    
print(fibonacci(5))
for i in range(6):
    print(f"F({i}) = {fibonacci(i)}")


# 1 fib(5) -> fib(4) И fib(3)
# 2 fib(4) -> fib(3) и fib(2)
# 3 fib(3) (в fib(4)) -> fib(2) и fib(1)
# 4 fib(2) -> базовый случай - 1
# 5 fib(1) -> базовый случай - 1
# 6 fib(3) -> 1+1 - 2
# 7 fib(2) -> базовый случай - 1
# 8 fib(4) -> 3 - 2+1
# 9 fib(3) (в fib(5) -> Как в шаге 3 - 2
# 10 fib(5) -> 3+2 - 5
# рекурсия имеет высокую сложность O(2^n) 
# из‑за повторных вычислений одних и тех же значений.