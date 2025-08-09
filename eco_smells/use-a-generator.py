# Variation 1: Simple case
def has_positive_numbers_v1(numbers):
    return any([n > 0 for n in numbers])


# Variation 2: Medium complexity
def has_expensive_items_v1(items):
    return all([item["price"] > 100 and item["in_stock"] for item in items])


# Variation 3: Nested list comp
def has_nested_condition_v1(matrix):
    return any([all([cell > 0 for cell in row]) for row in matrix])


# Variation 4: Extreme case
def complex_condition_v1(data):
    return any(
        [
            len([x for x in item["values"] if x % 2 == 0]) > 3
            and sum([y for y in item["values"] if y > 10]) < 100
            for item in data
            if item["active"]
        ]
    )
