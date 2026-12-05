def add(a, b):
    return a + b

def mult(a, b, func):
    return func(a, b) * 2


result = mult(3, 5, add)
print(result)  
