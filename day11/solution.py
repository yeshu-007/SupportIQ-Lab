CANDIDATE = {"f1": 0.86, "latency_ms": 180.0}
PROD = {"f1": 0.83, "latency_ms": 150.0}

SCORE_ROWS = [
    {"id": 1, "score": 0.91},
    {"id": 2, "score": 0.40},
    {"id": 3, "score": 0.70},
    {"id": 4, "score": 0.69},
]

def should_promote(candidate, prod, metric, min_delta):
    """Check whether the candidate meets the promotion criteria."""

    if metric not in candidate or metric not in prod:
        return False

    return candidate[metric] >= prod[metric] + min_delta

    raise NotImplementedError


def passes_gates(candidate, gates):
    """Return True if all promotion gates are satisfied."""

    for metric, (op, value) in gates.items():
        if metric not in candidate:
            return False

        if op == "min" and not candidate[metric] >= value:
            return False

        if op == "max" and not candidate[metric] <= value:
            return False

    return True

    raise NotImplementedError


def batch_predict(rows, threshold):
    """Return sorted IDs whose scores meet the threshold."""

    return sorted(
        row["id"] for row in rows
        if row["score"] >= threshold
    )

    raise NotImplementedError


if __name__ == "__main__":

    # Test promotion criteria
    assert should_promote(CANDIDATE, PROD, "f1", 0.02) is True
    assert should_promote(CANDIDATE, PROD, "f1", 0.05) is False
    assert should_promote(CANDIDATE, PROD, "accuracy", 0.02) is False

    # Test promotion gates
    assert passes_gates(CANDIDATE, {
        "f1": ("min", 0.85),
        "latency_ms": ("max", 200)
    }) is True

    assert passes_gates(CANDIDATE, {
        "latency_ms": ("max", 160)
    }) is False

    assert passes_gates(CANDIDATE, {
        "accuracy": ("min", 0.90)
    }) is False

    assert passes_gates(CANDIDATE, {}) is True

    # Test batch prediction
    assert batch_predict(SCORE_ROWS, 0.70) == [1, 3]
    assert batch_predict(SCORE_ROWS, 0.90) == [1]
    assert batch_predict(SCORE_ROWS, 1.00) == []
    assert batch_predict(SCORE_ROWS, 0.00) == [1, 2, 3, 4]
    assert batch_predict([], 0.70) == []
    assert batch_predict(SCORE_ROWS[::-1], 0.70) == [1, 3]
