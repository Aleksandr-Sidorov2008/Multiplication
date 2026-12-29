def multiply_double(a:int, b:int):
    """Multiplication by doubling and halving."""

    negative = (a < 0) != (b < 0)

    a = abs(a)
    b = abs(b)

    if a == 0 or b == 0:
        return 0

    if a < b:
        a, b = b, a

    s = 0

    while b > 0:
        if b % 2 == 1:
            s += a

        a += a
        b //= 2

    return -s if negative else s 