# Variation 1: Just over threshold (100 chars)
lambda1 = lambda x: x**2 + 2 * x + 1 if x > 0 else (x**3 - 3 * x**2 + 3 * x - 1 if x < 0 else 0)

# Variation 2: Medium complexity (150 chars)
lambda2 = lambda data: [
    item
    for item in data
    if item["active"]
    and item["value"] > 100
    and item["category"] in ("A", "B", "C")
    and not item.get("excluded", False)
]

# Variation 3: Very long (250 chars)
lambda3 = (
    lambda x, y, z: (x * y * z) / (x**2 + y**2 + z**2)
    if (x**2 + y**2 + z**2) != 0
    else 0
    + sum([i for i in range(10) if i % 2 == 0])
    - len([c for c in "abcdefghijklmnopqrstuvwxyz" if c in "aeiou"])
)

# Variation 4: Extreme case (400+ chars)
lambda4 = lambda dataset: [
    {
        "id": item["id"],
        "processed": True,
        "value": item["value"] * 1.2
        if item["type"] == "A"
        else (item["value"] * 0.8 if item["type"] == "B" else item["value"]),
        "status": "active" if item["value"] > threshold else "inactive",
        "timestamp": item.get("timestamp", default_time),
    }
    for item in dataset
    if item["valid"]
    and (item["value"] > min_value or item.get("special", False))
    and not item.get("deleted", False)
    and item["category"] in allowed_categories
]
