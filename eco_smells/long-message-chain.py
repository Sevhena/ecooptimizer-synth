class A:
    def get_b(self):
        return B()


class B:
    def get_c(self):
        return C()


class C:
    def get_d(self):
        return D()


class D:
    def get_value(self):
        return 42


# Variation 1: 3-level chain
def get_value_v1(a):
    return a.get_b().get_c().get_value()


# Variation 2: 4-level chain
def get_value_v2(a):
    return a.get_b().get_c().get_d().get_value()


# Variation 3: 5-level chain with operations
def get_value_v3(a):
    return a.get_b().get_c().get_d().get_value() * 2


# Variation 4: Extreme case (7-level chain)
class E:
    def get_f(self):
        return F()


class F:
    def get_g(self):
        return G()


class G:
    def get_h(self):
        return H()


class H:
    def get_value(self):
        return 100


def get_value_extreme(a):
    return (
        a.get_b().get_c().get_d().get_value()
        + a.get_b().get_c().get_e().get_f().get_g().get_h().get_value()
    )
