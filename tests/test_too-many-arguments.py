import pytest
from eco_smells.long_parameter_list import *


@pytest.mark.parametrize("iteration", range(30))
def test_long_params_6(benchmark, iteration):
    benchmark(process_data1, 1, 2, 3, 4, 5, 6)


@pytest.mark.parametrize("iteration", range(30))
def test_long_params_8(benchmark, iteration):
    benchmark(
        process_data2,
        "John",
        30,
        "123 Main St",
        "555-1234",
        "john@test.com",
        True,
        "2023-01-01",
        "2023-01-02",
    )


@pytest.mark.parametrize("iteration", range(30))
def test_long_params_10(benchmark, iteration):
    benchmark(process_data3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)


@pytest.mark.parametrize("iteration", range(30))
def test_long_params_extreme(benchmark, iteration):
    benchmark(process_data4, *range(1, 16))
