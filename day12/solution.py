import json


def _reject_json_constant(value: str) -> None:
    """Reject NaN and Infinity, which are outside the JSON standard."""
    raise ValueError(f"Invalid JSON constant: {value}")


def parse_json(text: str) -> dict | None:
    """Return the parsed JSON object, or None for invalid input."""
    try:
        result = json.loads(text, parse_constant=_reject_json_constant)
    except ValueError:
        return None

    return result if isinstance(result, dict) else None

    raise NotImplementedError


def validate_output(text: str, schema: dict[str, str]) -> list[str]:
    """Return sorted errors for missing fields and incorrect types."""
    data = parse_json(text)
    if data is None:
        return ["invalid_json"]

    allowed_types = {
        "str": (str,),
        "int": (int,),
        "float": (int, float),
        "bool": (bool,),
        "list": (list,),
    }

    errors = []
    for field, expected_type in schema.items():
        if field not in data:
            errors.append(f"missing:{field}")
        elif type(data[field]) not in allowed_types[expected_type]:
            errors.append(f"type:{field}")

    return sorted(errors)

    raise NotImplementedError


def backoff_schedule(
    base: float, factor: float, retries: int, cap: float
) -> list[float]:
    """Return one capped delay per retry, rounded to two decimal places."""
    return [round(min(cap, base * factor**i), 2) for i in range(retries)]

    raise NotImplementedError


if __name__ == "__main__":

    schema = {
        "category": "str",
        "priority": "int",
        "confidence": "float"
    }

    print(validate_output('{"category": "billing", "priority": true}', schema))
    # ['missing:confidence', 'type:priority']

    print(validate_output("[]", schema))
    # ['invalid_json']

    print(backoff_schedule(0.5, 2.0, 5, 4.0))
    # [0.5, 1.0, 2.0, 4.0, 4.0]

    # Test parse_json
    assert parse_json('{"category": "billing"}') == {"category": "billing"}
    assert parse_json("{}") == {}
    assert parse_json("[]") is None
    assert parse_json("null") is None
    assert parse_json("invalid") is None
    assert parse_json('{"score": NaN}') is None
    assert parse_json('{"score": Infinity}') is None

    # Test validate_output
    assert validate_output(
        '{"category": "billing", "priority": 1, "confidence": 0.95}',
        schema
    ) == []

    assert validate_output(
        '{"category": "billing", "priority": true}',
        schema
    ) == ["missing:confidence", "type:priority"]

    assert validate_output("[]", schema) == ["invalid_json"]

    assert validate_output("{}", schema) == [
        "missing:category",
        "missing:confidence",
        "missing:priority"
    ]

    assert validate_output(
        '{"category": "billing", "priority": 1, "confidence": true}',
        schema
    ) == ["type:confidence"]

    assert validate_output(
        '{"active": true, "tags": ["billing"]}',
        {"active": "bool", "tags": "list"}
    ) == []

    assert validate_output('{"score": 1}', {"score": "float"}) == []

    # Test backoff_schedule
    assert backoff_schedule(0.5, 2.0, 5, 4.0) == [
        0.5, 1.0, 2.0, 4.0, 4.0
    ]

    assert backoff_schedule(1.0, 2.0, 0, 4.0) == []
    assert backoff_schedule(1.0, 2.0, 4, 3.0) == [1.0, 2.0, 3.0, 3.0]
    assert backoff_schedule(0.333, 2.0, 3, 5.0) == [0.33, 0.67, 1.33]

    print("All tests passed successfully!")
