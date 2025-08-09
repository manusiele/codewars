def summation(num):
    total = 0
    expr_parts = []
    for i in range(1, num + 1):
        total += i
        expr_parts.append(str(i))
    expr = ' + '.join(expr_parts)
    return f"{total} ({expr})"

num = int(input("Enter a number: "))
print(summation(num))