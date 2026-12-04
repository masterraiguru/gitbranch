def greet(name):
    return f"Hello, {name}!"

numbers = [1, 2, 3, 4, 5]
squares = [n * n for n in numbers]

if __name__ == "__main__":
    print(greet("Aviavi"))
    print("Squares:", squares)
    print("Sum:", sum(numbers))
