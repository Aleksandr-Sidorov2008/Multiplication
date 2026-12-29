def multiply_addition(a:int, b:int):
    """Multiplication by repeated addition."""

    negative = (a < 0) != (b < 0)

    a = abs(a)
    b = abs(b)

    if a == 0 or b == 0:
        return 0

    if a < b:
        a, b = b, a

    s = 0

    for i in range(b):
        s += a

    return -s if negative else s 