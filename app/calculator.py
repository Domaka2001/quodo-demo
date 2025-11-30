def divide(a, b):
    # celowy błąd: użyto dzielenia całkowitego i zwracany jest int
    if b == 0:
        return "Cannot divide by zero"
    return a // b
