class StringConcatSmells:
    @staticmethod
    def small_concat():
        """Concatenate 100 strings (typical use case)"""
        result = ""
        for i in range(100):
            result += f"Item {i}, "
        return result

    @staticmethod
    def medium_concat():
        """Concatenate 1,000 strings (small batch)"""
        result = "START:"
        for i in range(1000):
            result += str(i) + ","
        return result

    @staticmethod
    def large_concat():
        """Concatenate 10,000 strings (memory spiky)"""
        result = ""
        for i in range(10_000):
            result += f"{i}:{i**2}|"
        return result

    @staticmethod
    def extreme_concat():
        """Concatenate with intermittent larger strings"""
        result = ""
        for i in range(50_000):
            result += f"ID_{i}_" + "X" * (i % 10)  # Varying string sizes
        return result
