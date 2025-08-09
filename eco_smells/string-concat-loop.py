# Variation 1: Small loop
def build_string_small():
    result = ""
    for i in range(10):
        result += str(i)
    return result


# Variation 2: Medium loop
def build_string_medium():
    result = ""
    for i in range(100):
        result += str(i)
    return result


# Variation 3: Large loop
def build_string_large():
    result = ""
    for i in range(1000):
        result += str(i)
    return result


# Variation 4: Extreme case
def build_string_extreme():
    result = ""
    for i in range(10000):
        result += str(i) + ":" + str(i**2)
    return result
