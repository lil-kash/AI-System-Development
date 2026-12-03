"""Simple linear prediction example."""


def predict(x: float, weight: float = 2.0, bias: float = 1.0) -> float:
    return weight * x + bias


if __name__ == "__main__":
    for value in [1, 2, 3, 4, 5]:
        print(f"x={value} -> y_pred={predict(value)}")
