from algorithms.column import multiply_column

def multiply_karatsuba_column(a:int,b:int):
    """Multiolication by Karatsuba method using column method as threshold"""
    
    negative = (a < 0) != (b < 0)
    a = abs(a)
    b = abs(b)
    if a == 0 or b == 0:
        return 0
    if len(str(a)) <= 150 :
        return multiply_column(a,b)
    if b < a:  # we choose bigger number as b
        a,b = b,a
    m = len(str(b))//2
        
    a1,a2 = a//10**m, a%10**m
    b1,b2 = b//10**m, b%10**m
    
    z1 = multiply_karatsuba_column(a1,b1)
    z2 = multiply_karatsuba_column(a2,b2,)
    z3 = multiply_karatsuba_column(a1+a2,b1+b2) - z1 - z2
    
    return -(z1*10**(2*m) + z3*10**m + z2) if negative else (z1*10**(2*m) + z3*10**m + z2)

def multiply_karatsuba_builtin(a:int,b:int):
    """Multiolication by Karatsuba method"""
    negative = (a < 0) != (b < 0)
    a = abs(a)
    b = abs(b)
    if a == 0 or b == 0:
            return 0
    if len(str(a)) <= 150 :
        return -a*b if negative else a*b
    if b < a:  # we choose bigger number as b
        a,b = b,a
    m = len(str(b))//2
    
    a1,a2 = a//10**m, a%10**m
    b1,b2 = b//10**m, b%10**m

    z1 = multiply_karatsuba_builtin(a1,b1)
    z2 = multiply_karatsuba_builtin(a2,b2)
    z3 = multiply_karatsuba_builtin(a1+a2,b1+b2) - z1 - z2

    return -(z1*10**(2*m) + z3*10**m + z2) if negative else (z1*10**(2*m) + z3*10**m + z2)