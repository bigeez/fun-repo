#!/usr/bin/env python3
"""Fibonacci sequence - three different approaches."""

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fib_generator(limit):
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b

print("Recursive (first 10):", [fib_recursive(i) for i in range(10)])
print("Iterative (first 10):", [fib_iterative(i) for i in range(10)])
print("Generator (under 100):", list(fib_generator(100)))
