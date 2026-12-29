import timeit
import sys
sys.set_int_max_str_digits(0)
import random
from addition import multiply_addition
from column import multiply_column
from doubling import multiply_double
from karatsuba import multiply_karatsuba_column, multiply_karatsuba_builtin

def generate_number(digits):
    first = str(random.randint(1, 9))
    rest = ''.join(str(random.randint(0, 9)) for _ in range(digits - 1))
    return int(first + rest)


if __name__ == "__main__":

    a = generate_number(1000)
    b = generate_number(1000)

    iterations = 30

    time_addition = timeit.timeit(
        lambda: multiply_addition(a, b),
        number=iterations
    ) / iterations

    time_double = timeit.timeit(
        lambda: multiply_double(a, b),
        number=iterations
    ) / iterations

    time_column = timeit.timeit(
        lambda: multiply_column(a, b),
        number=iterations
    ) / iterations

    time_karatsuba_column = timeit.timeit(
        lambda: multiply_karatsuba_column(a, b),
        number=iterations
    ) / iterations

    time_karatsuba_builtin = timeit.timeit(
            lambda: multiply_karatsuba_builtin(a, b),
            number=iterations
        ) / iterations

    time_builtin = timeit.timeit(
        lambda: a*b,
        number=iterations
    ) / iterations

    print(f"Multiplication with addition method:   {time_addition:.10f} s")
    print(f"Multiplication with doubling method:   {time_double:.10f} s")
    print(f"Multiplication with column method:     {time_column:.10f} s")
    print(f"Multiplication with karatsuba_column:  {time_karatsuba_column:.10f} s")
    print(f"Multiplication with karatsuba_builtin: {time_karatsuba_builtin:.10f} s")
    print(f"Multiplication with buitin function:   {time_builtin:.10f} s")