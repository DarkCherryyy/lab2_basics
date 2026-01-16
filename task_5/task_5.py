import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Функция {func.__name__} выполнилась за {end - start:.4f} сек")
        return result
    return wrapper

@timer
def sum_ab(a, b):
    result = a + b
    print(f"Сумма {a} + {b} = {result}")
    return result

@timer
def file_sum():
    with open("input.txt", "r") as f:
        line = f.read().strip()
        a, b = map(int, line.split())
    
    result = a + b
    
    with open("output.txt", "w") as f:
        f.write(str(result))
    
    print(f"Из файла: a={a}, b={b}, сумма={result}")
    return result

if __name__ == "__main__":
    sum_ab(5, 7)
    file_sum()