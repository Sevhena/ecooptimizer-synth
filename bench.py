import time
import importlib
from typing import Any
import argparse


def run_benchmarks(smell_classes: list[str], iterations: int = 30) -> dict[str, Any]:
    results = {}

    for class_path in smell_classes:
        module_name, class_name = class_path.rsplit(".", 1)
        module = importlib.import_module(module_name)
        smell_class = getattr(module, class_name)

        class_results = {}
        print(f"\n🔍 Benchmarking {class_name}...")

        # Find all methods that start with a lowercase letter (instance methods)
        methods = [
            method
            for method in dir(smell_class)
            if not method.startswith("_")
            and method[0].islower()
            and not method.startswith("attr_")
        ]

        for method_name in methods:
            method = getattr(smell_class, method_name)
            print(f"  ⏳ Running {method_name}...", end=" ", flush=True)

            start_time = time.perf_counter()
            for _ in range(iterations):
                result = method()  # All methods now take no arguments
            duration = time.perf_counter() - start_time

            class_results[method_name] = {
                "duration_total": duration,
                "duration_per_iter": duration / iterations,
                "iterations": iterations,
                "last_result": str(result)[:100],  # Truncate for display
            }
            print(f"✅ {duration / iterations:.4f}s/iter")

        results[class_name] = class_results

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the program for a given number of iterations.")
    parser.add_argument(
        "-n", "--iterations",
        type=int,
        default=30,
        help="Number of iterations to run"
    )
    args = parser.parse_args()

    # Configure which smell classes to benchmark
    SMELL_CLASSES = [
        "eco_smells.long_lambda.LongLambdaSmells",
        "eco_smells.string_concat.StringConcatSmells",
        "eco_smells.long_parameters.LongParameterSmells",
        "eco_smells.member_ignoring.MemberIgnoringSmells",
        "eco_smells.message_chains.MessageChainSmells",
        "eco_smells.list_comp_predicate.ListCompPredicateSmells",
    ]

    results = run_benchmarks(SMELL_CLASSES, iterations=args.iterations)

    # Print summary
    print("\n📊 Benchmark Summary:")
    for class_name, methods in results.items():
        print(f"\n{class_name}:")
        for method_name, data in methods.items():
            print(
                f"  {method_name}: {data['duration_per_iter']:.6f}s/iter "
                f"(total: {data['duration_total']:.2f}s)"
            )
