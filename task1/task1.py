def caching_fibonacci(n):
    if(not n.isdigit()):
        raise ValueError("Input must be an integer.")
    n = int(n)
    if(n < 1 or n > 997):
        raise ValueError("Input must be between 1 and 997 inclusive.")
    cache = {}
    def fibonacci(n):
        nonlocal cache
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]
        
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    
    return fibonacci(n)


if __name__ == "__main__":
    try:
        n = input("Enter a number to calculate its Fibonacci value (integer from 1 to 997): ")
        print(f"The Fibonacci number is: {caching_fibonacci(n)}")
    except ValueError as e:
        print(e)
    