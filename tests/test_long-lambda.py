import pytest
from eco_smells.long_lambda import *

test_data = [
    [1, 2, 3],
    [{"active": True, "value": 150, "category": "A", "excluded": False}],
    (5, 10, 15),
    [{"id": 1, "value": 200, "type": "A", "valid": True, "category": "X"} for _ in range(10)],
]


@pytest.mark.parametrize("iteration", range(30))
def test_lambda_100_chars(benchmark, iteration):
    benchmark(lambda1, iteration)


@pytest.mark.parametrize("iteration", range(30))
def test_lambda_150_chars(benchmark, iteration):
    benchmark(lambda2, test_data[1])


@pytest.mark.parametrize("iteration", range(30))
def test_lambda_250_chars(benchmark, iteration):
    benchmark(lambda3, *test_data[2])


@pytest.mark.parametrize("iteration", range(30))
def test_lambda_extreme(benchmark, iteration):
    benchmark(lambda4, test_data[3])
