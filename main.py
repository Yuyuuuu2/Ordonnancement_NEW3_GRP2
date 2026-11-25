import os
import copy

def fibonacci(n):
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)

k = int(input("Choose a number: "))
print (fibonacci(k))

