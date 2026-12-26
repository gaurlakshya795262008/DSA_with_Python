def fib(number):
    if number <= 1:
        return number
    return fib(number - 1) + fib(number - 2)  # Here, Every call makes two new more calls

print(fib(9))
