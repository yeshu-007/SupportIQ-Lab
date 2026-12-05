from copy import deepcopy


def record_run(store, params, metrics) -> int:
    run_id = len(store) + 1
    store.append({
        "run_id": run_id,
        "params": deepcopy(params),
        "metrics": deepcopy(metrics),
    })
    return run_id
    raise NotImplementedError


def best_run(store, metric, mode="max") -> int:
    if mode not in ("max", "min"):
        raise ValueError("mode must be 'max' or 'min'")

    direction = -1 if mode == "max" else 1
    candidates = (
        (direction * run["metrics"][metric], run["run_id"])
        for run in store
        if metric in run["metrics"]
    )
    return min(candidates, default=(0, -1))[1]
    raise NotImplementedError


def get_metric(store, run_id, metric) -> float | None:
    for run in store:
        if run["run_id"] == run_id:
            value = run["metrics"].get(metric)
            return None if value is None else round(float(value), 2)
    return None
    raise NotImplementedError


if __name__ == "__main__":
    store = []
    params = {"max_depth": 5}
    metrics = {"f1": 0.81, "loss": 0.246}

    assert record_run(store, params, metrics) == 1
    assert record_run(store, {"max_depth": 10}, {"f1": 0.83, "loss": 0.19}) == 2
    assert record_run(store, {"max_depth": 15}, {"f1": 0.83}) == 3

    params["max_depth"] = 99
    metrics["f1"] = 0.99
    assert store[0]["params"]["max_depth"] == 5
    assert get_metric(store, 1, "f1") == 0.81

    assert best_run(store, "f1") == 2
    assert best_run(store, "loss", mode="min") == 2
    assert best_run(store, "accuracy") == -1

    assert get_metric(store, 1, "loss") == 0.25
    assert get_metric(store, 3, "loss") is None
    assert get_metric(store, 99, "f1") is None
