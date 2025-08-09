from dataclasses import dataclass


# Variation 1: 6 parameters
def process_data1(a, b, c, d, e, f):
    return a + b - c * d / e + f


# Variation 2: 8 parameters with some complex types
def process_data2(name, age, address, phone, email, is_active, created_at, updated_at):
    return f"{name} ({age}) at {address}"


# Variation 3: 10 parameters with *args
def process_data3(a, b, c, *args):
    return a + b + c + sum(args)


# Variation 4: Extreme case with 15 parameters
def process_data4(p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15):
    return sum([p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15])
