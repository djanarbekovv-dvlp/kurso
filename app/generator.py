import random

def generate_arithmetic():
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    op = random.choice(['+', '-', '*', '/'])
    if op == '/':
        b = random.randint(1, 10)
        a = a * b
    expr = f"{a} {op} {b}"
    ans = round(eval(expr), 2)
    return expr, str(ans)

def generate_logic():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(['>', '<', '==', '!='])
    expr = f"{a} {op} {b}"
    ans = str(eval(expr))
    return expr, ans
