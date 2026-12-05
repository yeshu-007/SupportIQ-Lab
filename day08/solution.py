BATCH = [
    {"id": 1, "category": "billing",  "order_id": "A1", "ts": 1000},
    {"id": 2, "category": "shipping", "order_id": None, "ts": 1100},
    {"id": 3, "category": None,       "order_id": "A3", "ts": 1200},
    {"id": 4, "category": "billing",  "order_id": "",   "ts": 1250},
]

OLD_ROWS = [
    {"id": 1, "category": "billing", "order_id": "A1", "priority": 3},
    {"id": 2, "category": "billing", "order_id": "A2", "priority": 4},
]
NEW_ROWS = [
    {"id": 3, "category": "billing", "priority": 3, "sentiment": "neg"},
    {"id": 4, "category": "billing", "priority": 5, "sentiment": "pos"},
]

def null_rate(rows, field):
    """Return the fraction of rows where field is None or an empty string."""
    if not rows:
        return 0.0

    missing_count = 0
    for row in rows:
        value = row.get(field)
        if value is None or value == "":
            missing_count += 1

    return round(missing_count / len(rows), 2)

    raise NotImplementedError

def is_fresh(rows, now_ts, max_age_sec):
    """True if (now_ts - latest row ts) <= max_age_sec; False on empty input."""
    if not rows:
        return False

    latest_ts = max(row["ts"] for row in rows)
    return now_ts - latest_ts <= max_age_sec
    raise NotImplementedError

def schema_drift(old_rows, new_rows):
    """Return (sorted added keys, sorted removed keys) between two row-sets."""
    def schema_drift(old_rows, new_rows):
    old_columns = {key for row in old_rows for key in row}
    new_columns = {key for row in new_rows for key in row}
    return sorted(new_columns - old_columns), sorted(old_columns - new_columns)
    raise NotImplementedError

print("Category null rate:", null_rate(BATCH, "category"))
print("Order ID null rate:", null_rate(BATCH, "order_id"))

print("\nFresh within 50 seconds:", is_fresh(BATCH, now_ts=1300, max_age_sec=50))
print("Fresh within 49 seconds:", is_fresh(BATCH, now_ts=1300, max_age_sec=49))

print("\nAdded columns:", added)
print("Removed columns:", removed)
