"""Simple linear prediction example."""


def predict(x: float, weight: float = 2.0, bias: float = 1.0) -> float:
    return weight * x + bias


def predict_batch(values: list[float], weight: float = 2.0, bias: float = 1.0) -> list[float]:
    return [predict(x, weight=weight, bias=bias) for x in values]


def mean_squared_error(actual: list[float], predicted: list[float]) -> float:
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Inputs must be non-empty lists of equal length.")
    return sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual)


if __name__ == "__main__":
    xs = [1.0, 2.0, 3.0, 4.0, 5.0]
    y_true = [3.1, 4.9, 7.2, 8.8, 11.1]
    y_pred = predict_batch(xs)
    for x, pred in zip(xs, y_pred):
        print(f"x={x} -> y_pred={pred}")
    print(f"MSE: {mean_squared_error(y_true, y_pred):.4f}")
