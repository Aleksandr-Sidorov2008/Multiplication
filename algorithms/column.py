def multiply_column(a:int, b:int):
    """Multiplication by column method."""

    negative = (a < 0) != (b < 0)

    a = abs(a)
    b = abs(b)

    if a == 0 or b == 0:
        return 0

    if b < a:
        a, b = b, a

    s = 0
    i = 0

    while a != 0:
        k = a % 10 * b

        s += k * 10**i

        a //= 10
        i += 1

    return -s if negative else s 