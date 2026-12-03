"""Basic arithmetic calculator module."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    return a / b


if __name__ == "__main__":
    print("Add 10 + 5 =", add(10, 5))
    print("Subtract 10 - 5 =", subtract(10, 5))
    print("Multiply 10 * 5 =", multiply(10, 5))
    print("Divide 10 / 5 =", divide(10, 5))
