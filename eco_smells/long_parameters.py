class LongParameterSmells:
    @staticmethod
    def seven_parameters():
        def process(a, b, c, d, e, f, g):
            return a + b - c * d / e + f % g

        result = process(1, 2, 3, 4, 5, 6, 7)
        return result

    @staticmethod
    def eight_parameters():
        def create_profile(
            name, age, address, phone, email, is_active, created_at, updated_at
        ):
            return {"name": name, "contact": f"{phone}|{email}", "active": is_active}

        result = create_profile(
            "John",
            30,
            "123 Main St",
            "555-1234",
            "john@test.com",
            True,
            "2023-01-01",
            "2023-01-02",
        )
        return result

    @staticmethod
    def ten_parameters():
        def analyze_data(p1, p2, p3, p4, p5, p6, p7, p8, p9, p10):
            return sum([p1, p2, p3, p4, p5, p6, p7, p8, p9, p10]) / 10

        result = analyze_data(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
        return result

    @staticmethod
    def extreme_parameters():
        def mega_function(a1, a2, a3, a4, a5, b1, b2, b3, b4, b5, c1, c2, c3, c4, c5):
            return (sum([a1, a2, a3, a4, a5]) * sum([b1, b2, b3, b4, b5])) / sum(
                [c1, c2, c3, c4, c5]
            )

        result = mega_function(*range(1, 16))
        return result
