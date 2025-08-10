class LongLambdaSmells:
    @staticmethod
    def small_lambda():
        """Lambda with string processing (>100 chars)"""
        process_text = lambda text: (
            text.strip().lower().replace(' ', '_') 
            if len(text) > 3 
            else text.upper() + '!'
        )
        return process_text("  Hello World  ")  # -> "hello_world"


    @staticmethod
    def medium_lambda():
        process = lambda data: [
            item
            for item in data
            if item["active"]
            and item["value"] > 100
            and item["category"] in ("A", "B", "C")
            and not item.get("excluded", False)
        ]
        test_data = [
            {"active": True, "value": 150, "category": "A", "excluded": False}
            for _ in range(50)
        ]
        result = process(test_data)
        return result

    @staticmethod
    def large_lambda():
        transform = lambda x, y, z: (
            (x * y * z) / (x**2 + y**2 + z**2)
            if (x**2 + y**2 + z**2) != 0
            else 0
            + sum(i for i in range(10) if i % 2 == 0)
            - len([c for c in "abcdefghijklmnopqrstuvwxyz" if c in "aeiou"])
        )
        result = [transform(i, i + 1, i + 2) for i in range(100)]
        return result

    @staticmethod
    def extreme_lambda():
        pipeline = lambda dataset: [
            {
                "id": item["id"],
                "processed": True,
                "value": item["value"] * 1.2
                if item["type"] == "A"
                else (item["value"] * 0.8 if item["type"] == "B" else item["value"]),
                "status": "active" if item["value"] > 50 else "inactive",
            }
            for item in dataset
            if item["valid"] and not item.get("deleted", False)
        ]
        test_data = [
            {
                "id": i,
                "value": i * 10,
                "type": "A" if i % 2 == 0 else "B",
                "valid": True,
            }
            for i in range(200)
        ]
        result = pipeline(test_data)
        return result
