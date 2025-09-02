"""Solve linear equation
Solve quadratic equation
Expansion (e.g., (a+b)² → a²+2ab+b²)
Factorization (e.g., x²−4 → (x−2)(x+2))
Simplification of expression
Substitution (plug in values)

Secant (sec)
Cosecant (csc)

Derivative (d/dx)
Second derivative (d²/dx²)
Integral (∫)
Definite integral
Limit (lim)
Infinite series (Σ)
Infinite product (Π)
Matrix addition
Matrix subtraction
Matrix multiplication
Scalar multiplication (matrix × number)
Transpose of matrix (Aᵀ)
Determinant of matrix (det A)
Inverse of matrix (A⁻¹)
Dot product of vectors (·)
Cross product of vectors (×)
Vector magnitude (‖v‖)
Vector normalization (v/‖v‖)
Set union (A ∪ B)
Set intersection (A ∩ B)
Set difference (A − B)
Set complement (A′)
Cartesian product (A × B)
Logical AND (∧)
Logical OR (∨)
Logical NOT (¬)
Logical implication (⇒)
Logical equivalence (⇔)
Probability of event (P(A))
Conditional probability (P(A|B))
Expected value (E[X])
Variance (Var(X))
Standard deviation (σ)
Combination (nCr)
Permutation (nPr)
Congruence modulo n (a ≡ b mod n)
Complex addition
Complex multiplication
Complex conjugate (z̄)
Modulus of complex number (|z|)
Euler’s formula (e^(ix))
Differential equation solving
Laplace transform
Inverse Laplace transform
Fourier transform
Inverse Fourier transform"""


from decimal import Decimal
import math

def addition(x, y):
    return float(x) + float(y)


def subtraction(x, y):
    return float(x) - float(y)


def multiplication(x, y):
    return float(x) * float(y)



def division(x, y):
    try:
        return float(x)/float(y)
    except ZeroDivisionError:
        return 'cannot do division by zero'



def modulus(x, y):
    try:
        return float(x) % float(y)
    except ZeroDivisionError:
        return 'cannot do division by zero'


def exponentiation(x, y):
    return float(x) ** float(y)


def root(x, y):
    if float(y) == 0:
        return 1
    else:
       return float(x) ** (1/float(y))


def factorial(x):
    if float(x) >= 0:
        return math.factorial(int(x))
    else:
        return 'cannot do factorial with number less than zero'


def absolute_value(x):
    if float(x) >= 0:
        return float(x)
    else:
        return 0 - float(x)


def floor(x):
    return math.floor(float(x))


def ceiling(x):
    return math.ceil(float(x))


def rounding(x,y):
    x = float(x)
    if x != int(x):
        return f'{x} is not integer'
    x = int(x)
    rounding_place = float(y) - 1
    if rounding_place >= len(str(x)):
        return 'cannot do round with those variables'
    c = 10**rounding_place
    d = Decimal(str(x)) / Decimal(str(c))
    a = d - int(d)
    if a >= 0.5:
        d = int(d) + 1
        d = d + a
    return int(d) * (10**rounding_place)

"""""""""UNPASSED TO CALC"""""""""

"""
to sin, cos, tan and cot i need only x variable. this variable means the degrees"""
def sine(x):
    return math.sin(x)

def cosine(x):
    return math.cos(x)

def tangent(x):
    return math.tan(x)

def cotangent(x):
    try:
        return math.cos(x)/math.sin(x)
    except ZeroDivisionError:
        return 'cannot divide by zero'

"""
in arcsine, arccosine and arctangent i need only 1 variable. this variable have to be between -1 and 1. this variable means sin(x)"""

def is_variable_in_modulus_of_1(x):
    try:
        if -1 <= x <= 1:
            return True
        else:
            return False
    except ValueError:
        return False


def arcsine(x):
    is_x_right = is_variable_in_modulus_of_1(x)
    if not is_x_right:
        return 'input correct value'
    return math.asin(x)

def arccosine(x):
    is_x_right = is_variable_in_modulus_of_1(x)
    if not is_x_right:
        return 'input correct value'
    return math.acos(x)

def arctangent(x):
    is_x_right = is_variable_in_modulus_of_1(x)
    if not is_x_right:
        return 'input correct value'
    return math.atan(x)

def degrees_to_radians(x):
    return math.radians(x)

def radians_to_degrees(x):
    return math.degrees(x)


