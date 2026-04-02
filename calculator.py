def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # TODO: 没有处理除以零的情况
    if b == 0:
      	raise ValueError("除数不能为零")
    return a / b
