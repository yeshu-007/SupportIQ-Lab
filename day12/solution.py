import json


def _reject_json_constant(value: str) -> None:
    """Reject NaN and Infinity, which are outside the JSON standard."""
    raise ValueError(f"Invalid JSON constant: {value}")


def parse_json(text: str) -> dict | None:
    """Return the parsed JSON object, or None for invalid input."""
    try:
        data = json.loads(text, parse_constant=_reject_json_constant)

        if isinstance(data, dict):
            return data

        return None

    except ValueError:
        return None

    raise NotImplementedError


def validate_output(text: str, schema: dict[str, str]) -> list[str]:
    """Return sorted errors for missing fields and incorrect types."""
    data = parse_json(text)

    if data is None:
        return ["invalid_json"]

    errors = []

    types = {
        "str": str,
        "int": int,
        "float": float,
        "bool": bool,
        "list": list
    }

    for field, expected in schema.items():

        if field not in data:
            errors.append(f"missing:{field}")
            continue

        actual = type(data[field])

        if expected == "float":
            if actual not in (int, float):
                errors.append(f"type:{field}")

        elif actual != types[expected]:
            errors.append(f"type:{field}")

    return sorted(errors)

    raise NotImplementedError


def backoff_schedule(
    base: float, factor: float, retries: int, cap: float
) -> list[float]:
    """Return one capped delay per retry, rounded to two decimal places."""
    delays = []

    for i in range(retries):
        delay = base * factor ** i
        delay = min(delay, cap)
        delays.append(round(delay, 2))

    return delays

    raise NotImplementedError


if __name__ == "__main__":

    schema = {
        "category": "str",
        "priority": "int",
        "confidence": "float"
    }

    # Test JSON parsing
    assert parse_json('{"id": 1}') == {"id": 1}
    assert parse_json("[]") is None
    assert parse_json("invalid") is None
    assert parse_json("{}") == {}
    assert parse_json('{"score": NaN}') is None

    # Test schema validation
    assert validate_output(
        '{"category": "billing", "priority": 1, "confidence": 0.9}',
        schema
    ) == []

    assert validate_output(
        '{"category": "billing", "priority": true}',
        schema
    ) == ["missing:confidence", "type:priority"]

    assert validate_output("[]", schema) == ["invalid_json"]

    assert validate_output(
        '{"confidence": true}', {"confidence": "float"}
    ) == ["type:confidence"]

    # Test exponential backoff
    assert backoff_schedule(0.5, 2.0, 5, 4.0) == [
        0.5, 1.0, 2.0, 4.0, 4.0
    ]

    assert backoff_schedule(1.0, 2.0, 0, 4.0) == []
    assert backoff_schedule(1.0, 2.0, 3, 10.0) == [1.0, 2.0, 4.0]

    print("All tests passed successfully!")
