import random
from datetime import datetime, timedelta


class ListCompPredicateSmells:
    @staticmethod
    def small_case():
        """List comp inside any() with 1K elements"""
        numbers = [random.randint(0, 100) for _ in range(1_000)]
        return any([x > 90 and x % 7 == 0 for x in numbers])

    @staticmethod
    def medium_case():
        """List comp inside all() with 10K elements"""
        users = [
            {"active": random.random() > 0.3, "score": random.gauss(50, 15)}
            for _ in range(10_000)
        ]
        return all([u["active"] and u["score"] > 30 for u in users])

    @staticmethod
    def large_case():
        """Nested conditions in any() with 100K elements"""
        transactions = [
            {
                "amount": random.randint(10, 1000),
                "fraud": random.random() < 0.1,
                "time": datetime.now() - timedelta(hours=random.randint(0, 72)),
            }
            for _ in range(100_000)
        ]
        return any(
            [
                t["amount"] > 500 and t["fraud"] and t["time"].hour < 3
                for t in transactions
            ]
        )

    @staticmethod
    def extreme_case():
        """Complex predicate in all() with 1M elements"""
        logs = [
            {
                "status": random.choice(["success", "failed", "pending"]),
                "latency": random.expovariate(1 / 30),
                "path": random.choice(["/api", "/admin", "/user", "/login"]),
            }
            for _ in range(1_000_000)
        ]
        return all(
            [
                log["status"] == "success"
                or (log["latency"] < 100 and log["path"].startswith("/api"))
                for log in logs
            ]
        )
