import pytest
from eco_smells.long_message_chain import *


@pytest.fixture
def a_instance():
    return A()


@pytest.fixture
def e_instance():
    e = E()
    # Setup complex chain
    e.b = B()
    e.b.c = C()
    e.b.c.e = E()
    e.b.c.e.f = F()
    e.b.c.e.f.g = G()
    e.b.c.e.f.g.h = H()
    return e


@pytest.mark.parametrize("iteration", range(30))
def test_message_chain_3(benchmark, iteration, a_instance):
    benchmark(get_value_v1, a_instance)


@pytest.mark.parametrize("iteration", range(30))
def test_message_chain_4(benchmark, iteration, a_instance):
    benchmark(get_value_v2, a_instance)


@pytest.mark.parametrize("iteration", range(30))
def test_message_chain_5(benchmark, iteration, a_instance):
    benchmark(get_value_v3, a_instance)


@pytest.mark.parametrize("iteration", range(30))
def test_message_chain_extreme(benchmark, iteration, e_instance):
    benchmark(get_value_extreme, e_instance)
