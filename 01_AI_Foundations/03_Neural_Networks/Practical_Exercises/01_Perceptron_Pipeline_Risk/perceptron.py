# Pure-Python single-layer perceptron teaching example (zero external dependencies).
# Features: [files_changed_norm (0..1), failed_tests_norm (0..1), off_hours (0 or 1)]
# Label:    0 = low risk, 1 = high risk

DATASET = [
    ([0.1, 0.0, 0.0], 0),
    ([0.2, 0.0, 0.0], 0),
    ([0.15, 0.1, 0.0], 0),
    ([0.3, 0.0, 1.0], 0),
    ([0.8, 0.4, 1.0], 1),
    ([0.9, 0.5, 0.0], 1),
    ([0.7, 0.6, 1.0], 1),
    ([0.6, 0.2, 1.0], 1),
]


def predict(x: list[float], weights: list[float], bias: float) -> int:
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    return 1 if z >= 0.0 else 0


def train(data, lr: float = 0.2, epochs: int = 15):
    weights = [0.0, 0.0, 0.0]
    bias = 0.0
    for epoch in range(1, epochs + 1):
        errors = 0
        for x, y in data:
            y_hat = predict(x, weights, bias)
            err = y - y_hat
            if err != 0:
                errors += 1
                weights = [w + lr * err * xi for w, xi in zip(weights, x)]
                bias += lr * err
        if epoch in (1, 2, 5, epochs) or errors == 0:
            print(f"Epoch {epoch:2d} | errors={errors} | weights={[round(w, 3) for w in weights]} | bias={round(bias, 3)}")
        if errors == 0:
            break
    return weights, bias


def main():
    print("Training perceptron on CI/CD deployment risk features...\n")
    weights, bias = train(DATASET)

    tests = [
        ([0.1, 0.0, 0.0], "Small clean Tuesday change"),
        ([0.85, 0.3, 1.0], "Large Friday-night release with test failures"),
        ([0.5, 0.5, 0.0], "Medium change with half tests failing"),
    ]
    print("\nPredictions on unseen deployments:")
    for feats, desc in tests:
        label = "HIGH RISK" if predict(feats, weights, bias) == 1 else "LOW RISK"
        print(f"  [{label:<9}] {desc} {feats}")


if __name__ == "__main__":
    main()
