"""Check strengthened PC-90441 bounds. Run after the three original certificates."""

from fractions import Fraction as F
from flint import arb, ctx


def test(gain, constant):
    S = F(".172")
    L = F(".65")
    assert F(".153") + S * F("2.8") < L
    assert F(".8003") - F(".105") > F(".695")
    a = F(".695") - gain * (1 + L**2 / 5)
    b = F(".18") + gain * S * L / 5
    c = F(".11") - gain * S**2 / 5
    assert min(a, c, a * c - b**2) > 0
    assert gain * S**2 < F(".26")
    u = F(".33")
    assert u * S * S < F(".01") and 47300000 + u * S * S < 48000000
    qt = (gain - F(".01")) * u / F("5.47") - F(".07") * u * u
    assert min(qt * F(".49") ** 4, F(".01") * F(".49") ** 2) > constant
    assert F(".49") ** 2 / 16 > constant * (F(".087") + F(".55") ** 2)
    assert constant * F(".55") ** 2 * (F(".087") + F(".55") ** 2) < F(".0001")
    assert constant * F("1.087") < F(".001")
    print("shifted matrix", a, b, c, "determinant", a * c - b * b)
    print("quartic times .49^4", qt * F(".49") ** 4, float(qt * F(".49") ** 4))


def wide():
    ctx.prec = 256
    R = arb
    q = (-2 * R.pi()).exp()
    z = 1 + 2 * sum(q ** (j * j) for j in range(1, 6))
    tail = 2 * q**36 / (1 - q**13)
    assert (z * z - 1).sqrt() > R(".08650") and ((z + tail) ** 2 - 1).sqrt() < R(
        ".08651"
    )
    a = R(".020373")
    for t, e in [(R(2).log() / 2, R(".0001")), (R(".55"), R(".001"))]:
        g = (-R.pi() * (-t).exp()).exp()
        k = R(2).sqrt() * (1 + g) / 4
        den = R(".08650") / a - k
        assert (
            den > 0
            and a + e < R(".022")
            and R(".022").sqrt() * R(2).sqrt() * (1 + g) < 2
        )
        slack = R(2).sqrt() * g - R(".08651") * (1 + e / a) - 1 / (4 * den)
        print("wide-case slack", slack.str(16))
        assert slack > R(".0015")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    test(F(".34"), F(".0007"))
    wide()
    for v, c in [(".341", ".0007"), (".34", ".00071")]:
        try:
            test(F(v), F(c))
        except AssertionError:
            print("rejected stronger test", v, c)
        else:
            raise AssertionError("negative control passed")
