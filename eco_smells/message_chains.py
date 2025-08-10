import hashlib
import statistics
import random
from datetime import datetime, timedelta


class MessageChainSmells:
    class DataPipeline:
        def __init__(self):
            self._data = []
            self._processed = []
            self._stats = {}
            self._hashes = []
            self._analytics = {}

        def generate_initial_dataset(self, size=50_000):
            self._data = [
                {
                    "user_id": i,
                    "name": f"user_{i}",
                    "email": f"user_{i}@domain.com",
                    "age": random.randint(18, 80),
                    "score": random.gauss(50, 15),
                    "is_active": random.random() > 0.3,
                    "signup_date": datetime.now()
                    - timedelta(days=random.randint(0, 1000)),
                    "metadata": {f"k_{j}": random.random() for j in range(5)},
                }
                for i in range(size)
            ]
            return self

        def filter_active_users(self):
            self._data = [u for u in self._data if u["is_active"]]
            return self

        def add_computed_fields(self):
            for user in self._data:
                user["age_group"] = user["age"] // 10 * 10
                user["score_band"] = (
                    "high"
                    if user["score"] > 70
                    else "low"
                    if user["score"] < 30
                    else "medium"
                )
                user["email_provider"] = user["email"].split("@")[-1]
            return self

        def calculate_demographics(self):
            ages = [u["age"] for u in self._data]
            self._stats["age"] = {
                "mean": statistics.mean(ages),
                "stdev": statistics.stdev(ages),
                "bins": {f"{i}-{i + 9}": 0 for i in range(10, 81, 10)},
            }
            for u in self._data:
                bin_key = f"{u['age_group']}-{u['age_group'] + 9}"
                self._stats["age"]["bins"][bin_key] += 1
            return self

        def compute_engagement_metrics(self):
            scores = [u["score"] for u in self._data]
            self._stats["engagement"] = {
                "avg_score": statistics.mean(scores),
                "score_dist": {
                    "high": len([s for s in scores if s > 70]),
                    "medium": len([s for s in scores if 30 <= s <= 70]),
                    "low": len([s for s in scores if s < 30]),
                },
            }
            return self

        def hash_sensitive_data(self):
            self._hashes = [
                {
                    "user_id": u["user_id"],
                    "hash": hashlib.sha256(
                        f"{u['user_id']}{u['email']}{u['signup_date']}".encode()
                    ).hexdigest(),
                }
                for u in self._data
            ]
            return self

        def analyze_metadata(self):
            self._analytics["metadata"] = {
                "key_counts": {},
                "value_stats": {"sum": 0, "count": 0},
            }
            for u in self._data:
                for k, v in u["metadata"].items():
                    self._analytics["metadata"]["key_counts"][k] = (
                        self._analytics["metadata"]["key_counts"].get(k, 0) + 1
                    )
                    self._analytics["metadata"]["value_stats"]["sum"] += v
                    self._analytics["metadata"]["value_stats"]["count"] += 1
            return self

        def build_final_report(self):
            return {
                "user_count": len(self._data),
                "stats": self._stats,
                "hash_samples": random.sample(self._hashes, min(5, len(self._hashes))),
                "analytics": self._analytics,
            }

    @staticmethod
    def short_chain():
        """3-level chain"""
        return (
            MessageChainSmells.DataPipeline()
            .generate_initial_dataset(10_000)
            .filter_active_users()
            .build_final_report()
        )

    @staticmethod
    def medium_chain():
        """6-level chain"""
        return (
            MessageChainSmells.DataPipeline()
            .generate_initial_dataset(25_000)
            .filter_active_users()
            .add_computed_fields()
            .calculate_demographics()
            .hash_sensitive_data()
            .build_final_report()
        )

    @staticmethod
    def long_chain():
        """8-level chain with medium data set"""
        return (
            MessageChainSmells.DataPipeline()
            .generate_initial_dataset(50_000)
            .filter_active_users()
            .add_computed_fields()
            .calculate_demographics()
            .compute_engagement_metrics()
            .hash_sensitive_data()
            .analyze_metadata()
            .build_final_report()
        )

    @staticmethod
    def extreme_chain():
        """8-level chain with large data set"""
        return (
            MessageChainSmells.DataPipeline()
            .generate_initial_dataset(100_000)
            .filter_active_users()
            .add_computed_fields()
            .calculate_demographics()
            .compute_engagement_metrics()
            .hash_sensitive_data()
            .analyze_metadata()
            .build_final_report()
        )
