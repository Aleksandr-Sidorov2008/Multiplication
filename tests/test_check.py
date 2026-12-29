import sys
sys.set_int_max_str_digits(0)
from algorithms.addition import multiply_addition
from algorithms.column import multiply_column
from algorithms.doubling import multiply_double
from algorithms.karatsuba import multiply_karatsuba_column, multiply_karatsuba_builtin

def test_addition():
    assert multiply_addition(548,86565) == 47437620

def test_double():
    assert multiply_double(548,86565) == 47437620

def test_column():
    assert multiply_column(548,86565) == 47437620

def test_karatsuba_column():
    assert multiply_karatsuba_column(548,86565) == 47437620

def test_karatsuba_builtin():
    assert multiply_karatsuba_builtin(548,86565) == 47437620