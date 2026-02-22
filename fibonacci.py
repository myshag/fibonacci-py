def fibonacci(n):
    """Рекурсивная функция Фибоначчи"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

if __name__ == "__main__":
    # Вычисляем первые 15 чисел Фибоначчи
    results = [fibonacci(i) for i in range(15)]
    print("Первые 15 чисел Фибоначчи:", results)