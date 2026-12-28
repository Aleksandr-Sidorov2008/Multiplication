import timeit
import sys
sys.set_int_max_str_digits(0)
import random
import statistics

def generate_number(digits):
    first = str(random.randint(1, 9))
    rest = ''.join(str(random.randint(0, 9)) for _ in range(digits - 1))
    return int(first + rest)


a = generate_number(100000)
b = generate_number(100000)

print("Первое число:", len(str(a)), "цифр")
print("Второе число:", len(str(b)), "цифр")

def multiply_sum(a, b):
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


def multiply_double(a, b):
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


def multiply_column(a, b):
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

def multiply_karatsuba(a,b,THRESHOLD):
    """Multiolication by Karatsuba method"""
    negative = (a < 0) != (b < 0)
    a = abs(a)
    b = abs(b)
    if a == 0 or b == 0:
            return 0
    if len(str(a)) <= THRESHOLD :
        return -a*b if negative else a*b
    if b < a:  # we choose bigger number as b
        a,b = b,a
    m = len(str(b))//2
    
    a1,a2 = a//10**m, a%10**m
    b1,b2 = b//10**m, b%10**m

    z1 = multiply_karatsuba(a1,b1,THRESHOLD)
    z2 = multiply_karatsuba(a2,b2,THRESHOLD)
    z3 = multiply_karatsuba(a1+a2,b1+b2,THRESHOLD) - z1 - z2

    return -(z1*10**(2*m) + z3*10**m + z2) if negative else (z1*10**(2*m) + z3*10**m + z2)

def multiply_karatsuba_column(a,b,THRESHOLD):
    """Multiolication by Karatsuba method"""
    
    negative = (a < 0) != (b < 0)
    a = abs(a)
    b = abs(b)
    if a == 0 or b == 0:
        return 0
    if len(str(a)) <= THRESHOLD :
        return multiply_column(a,b)
    if b < a:  # we choose bigger number as b
        a,b = b,a
    m = len(str(b))//2
        
    a1,a2 = a//10**m, a%10**m
    b1,b2 = b//10**m, b%10**m
    
    z1 = multiply_karatsuba_column(a1,b1,THRESHOLD)
    z2 = multiply_karatsuba_column(a2,b2,THRESHOLD)
    z3 = multiply_karatsuba_column(a1+a2,b1+b2,THRESHOLD) - z1 - z2
    
    return -(z1*10**(2*m) + z3*10**m + z2) if negative else (z1*10**(2*m) + z3*10**m + z2)

if __name__ == "__main__":

    '''try:
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))

    except ValueError:
        print("Wrong value!")
        raise SystemExit'''

    # Calculate results
    #result_sum = multiply_sum(a, b)
    result_double = multiply_double(a, b)
    result_column = multiply_column(a, b)
    result_builtin = a * b
    result_karatsuba = multiply_karatsuba(a,b,1000)
    result_karatsuba_column = multiply_karatsuba_column(a,b,1000)

    # Check correctness
    if result_double == result_column == result_builtin == result_karatsuba == result_karatsuba_column:
        print("\nВсе алгоритмы дали правильный результат!")
    else:
        print("\nОшибка: результаты алгоритмов не совпадают!")

    #print(f"\nПроизведение: {result_builtin}")

    # Benchmark
    number = 30

    '''elapsed_sum = timeit.timeit(
        lambda: multiply_sum(a, b),
        number=10
    ) / 10'''
    
    print("Количество цифр первого числа:", len(str(a)))
    print("Количество цифр второго числа:", len(str(b)))
    elapsed_double = timeit.timeit(
        lambda: multiply_double(a, b),
        number=number
    ) / number
    print(f"Doubling method:   {elapsed_double:.10f} с")
    '''elapsed_column = timeit.timeit(
        lambda: multiply_column(a, b),
        number=number
    ) / number
    print(f"Column method:     {elapsed_column:.10f} с")'''
    elapsed_builtin = timeit.timeit(
        lambda: a * b,
        number=number
    ) / number
    print(f"Built-in (*):      {elapsed_builtin:.10f} с")
    for THRESHOLD in range (40,201,10):
        times = timeit.repeat(
        lambda: multiply_karatsuba_column(a, b, THRESHOLD),
        number=10,
        repeat=5
        )

        average_times = [t / 10 for t in times]
        median_time = statistics.median(average_times)

        print(
        f"Karatsuba column, threshold = {THRESHOLD}: "
        f"{median_time:.10f} с"
        )
    elapsed_karatsuba = timeit.timeit(
        lambda: multiply_karatsuba(a,b,4999),
        number=number
    ) / number
    print(f"Karatsuba method for threshold = 4999:  {elapsed_karatsuba:.10f} c")
    elapsed_karatsuba_column = timeit.timeit(
            lambda: multiply_karatsuba_column(a,b,400),
            number = number
    ) / number
    print(f"Karatsuba column for threshold = 400:  {elapsed_karatsuba_column:.10f}")
    elapsed_karatsuba_column = timeit.timeit(
                lambda: multiply_karatsuba_column(a,b,500),
                number = number
        ) / number
    print(f"Karatsuba column for threshold = 500:  {elapsed_karatsuba_column:.10f}")
    # Print results
    #print("\n--- Время выполнения ---")

    #print(f"Repeated addition: {elapsed_sum:.10f} с")
    
