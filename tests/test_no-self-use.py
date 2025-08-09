import pytest
from eco_smells.member_ignoring_method import StringProcessor

test_strings = ["hello", "racecar", "python", "a" * 1000]


@pytest.mark.parametrize("iteration", range(30))
def test_reverse_string(benchmark, iteration):
    benchmark(StringProcessor.reverse_string, test_strings[iteration % 4])


@pytest.mark.parametrize("iteration", range(30))
def test_count_vowels(benchmark, iteration):
    benchmark(StringProcessor.count_vowels, test_strings[iteration % 4])


@pytest.mark.parametrize("iteration", range(30))
def test_is_palindrome(benchmark, iteration):
    benchmark(StringProcessor.is_palindrome, test_strings[iteration % 4])
