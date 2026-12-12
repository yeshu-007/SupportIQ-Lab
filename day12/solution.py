import json


def _reject_json_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def parse_json(text):
    """Return the parsed JSON object, or None for invalid input."""
    try:
        data = json.loads(text, parse_constant=_reject_json_constant)
        return data if isinstance(data, dict) else None
    except ValueError:
        return None

    raise NotImplementedError


def validate_output(text, schema):
    """Return sorted errors for missing fields and incorrect types."""
    data = parse_json(text)

    if data is None:
        return ["invalid_json"]

    types = {
        "str": (str,),
        "int": (int,),
        "float": (int, float),
        "bool": (bool,),
        "list": (list,)
    }

    errors = []

    for field, expected in schema.items():
        if field not in data:
            errors.append(f"missing:{field}")
        elif type(data[field]) not in types[expected]:
            errors.append(f"type:{field}")

    return sorted(errors)

    raise NotImplementedError


def backoff_schedule(base, factor, retries, cap):
    """Return one capped delay per retry, rounded to two decimal places."""
    return [round(min(cap, base * factor**i), 2) for i in range(retries)]

    raise NotImplementedError


if __name__ == "__main__":
    # Test JSON parsing
    assert parse_json('{"id": 1}') == {"id": 1}
    assert parse_json("[]") is None
    assert parse_json("invalid") is None
    assert parse_json('{"x": NaN}') is None

    # Test schema validation
    assert validate_output('{"id": 1}', {"id": "int"}) == []
    assert validate_output('{"id": true}', {"id": "int"}) == ["type:id"]
    assert validate_output('{"x": true}', {"x": "float"}) == ["type:x"]
    assert validate_output("{}", {"id": "int"}) == ["missing:id"]
    assert validate_output("[]", {}) == ["invalid_json"]

    # Test exponential backoff
    assert backoff_schedule(0.5, 2, 5, 4) == [0.5, 1, 2, 4, 4]
    assert backoff_schedule(1, 2, 0, 4) == []

    print("All tests passed!")
