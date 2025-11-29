# 小さな計算モジュール（ユニットテスト向け）
def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b

def greet(name):
    print(f"Hello, {name}!")
    return f"Hello, {name}!"
