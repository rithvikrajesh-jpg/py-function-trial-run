def fibonacci(n):
    if n == 0:
        return 0
    else:
        return fibonacci(n - 1) + 2

# Print the first 10 terms of the sequence
for i in range(10):
    print(fibonacci(i), end=' ')
