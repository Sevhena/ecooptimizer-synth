import pytest
from eco_smells.list_comp_in_predicate import *

test_data = [
    [1, -2, 3, -4, 5],  # For has_positive_numbers
    [{"price": 150, "in_stock": True}, {"price": 50, "in_stock": True}],  # For has_expensive_items
    [[1, 2, 3], [-1, -2, -3], [0, 0, 0]],  # For has_nested_condition
    [
        {"values": [12, 14, 16, 18, 20], "active": True},  # For complex_condition
        {"values": [1, 3, 5, 7], "active": True},
    ],
]


@pytest.mark.parametrize("iteration", range(30))
def test_list_comp_simple(benchmark, iteration):
    benchmark(has_positive_numbers_v1, test_data[0])


@pytest.mark.parametrize("iteration", range(30))
def test_list_comp_medium(benchmark, iteration):
    benchmark(has_expensive_items_v1, test_data[1])


@pytest.mark.parametrize("iteration", range(30))
def test_list_comp_nested(benchmark, iteration):
    benchmark(has_nested_condition_v1, test_data[2])


@pytest.mark.parametrize("iteration", range(30))
def test_list_comp_extreme(benchmark, iteration):
    benchmark(complex_condition_v1, test_data[3])
