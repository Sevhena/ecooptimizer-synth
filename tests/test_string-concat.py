import pytest
from eco_smells.string_concat_in_loop import *


@pytest.mark.parametrize("iteration", range(30))
def test_string_concat_small(benchmark, iteration):
    benchmark(build_string_small)


@pytest.mark.parametrize("iteration", range(30))
def test_string_concat_medium(benchmark, iteration):
    benchmark(build_string_medium)


@pytest.mark.parametrize("iteration", range(30))
def test_string_concat_large(benchmark, iteration):
    benchmark(build_string_large)


@pytest.mark.parametrize("iteration", range(30))
def test_string_concat_extreme(benchmark, iteration):
    benchmark(build_string_extreme)
