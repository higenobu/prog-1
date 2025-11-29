# 小さな計算モジュールの例
def add(a, b):
    """2つの数を足す"""
    return a + b

def divide(a, b):
    """ゼロ除算の例外を発生させる可能性がある除算"""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b

def greet(name):
    """副作用（print）を持つ簡単な関数"""
    print(f"Hello, {name}!")
    return f"Hello, {name}!"
