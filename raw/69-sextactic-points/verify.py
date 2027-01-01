"""原稿 69 辅助核对。Python 3 + SymPy，全部采用精确运算。"""
from itertools import permutations
from sympy import Matrix, Poly, Rational, cancel, expand, sqrt, symbols

X, Y, Z, r = symbols('X Y Z r')
h = Rational(1, 2)
gold = (5 + 3*sqrt(5))/10


def cubic(q, x, y, z):
    # 为免引入 sqrt(3)，将正文中的 Y 写成 sqrt(3) y。
    return (q-1)*(x**3 - 9*x*y*y) + (q*q-q+1)*(x*x+3*y*y)*z - q*q*z**3


def points(q):
    return [Matrix([x, y, 1]) for x, y in
            [(-h, -h), (q*h, -q*h), (1, 0), (q*h, q*h), (-h, h), (-q, 0)]]


def basic():
    for P in points(r):
        assert expand(cubic(r, *P)) == 0
    p = points(r)[1]
    w = 3*p[1]/(p[0]-1)
    assert cancel(2*w/(w+3)-r) == 0
    assert expand((3*gold)-(2+sqrt(5))*(2-gold)) == 0
    B, C = r*r-r+1, r-1
    assert expand(cubic(r, X, Y, 1) - ((X+r)*(X-1)*(C*X+r)+3*(B-3*C*X)*Y**2)) == 0

    def T(x):
        return x/(B-3*C*x)

    mu = cancel((T(-r/C)-T(-r))/(T(1)-T(-r)))
    assert cancel(mu-r*(r-2)**3/(C*(r+1)**3)) == 0
    assert cancel(1-mu-(2*r-1)**3/(C*(r+1)**3)) == 0
    assert cancel((1-mu).subs(r, Rational(7, 5))-Rational(135, 128)) == 0
    assert ((1-mu).subs(r, gold)-(5-sqrt(5))/2).simplify() == 0


def frame(p, order):
    mat = Matrix.hstack(*(p[i] for i in order[:3]))
    coeff = (mat.inv()*p[order[3]]).applyfunc(lambda x: x.simplify())
    return (mat*Matrix.diag(*coeff)).applyfunc(expand)


def check(q, expected):
    p = points(q)[:5]
    Q = frame(p, range(5)).inv().applyfunc(lambda x: x.simplify())
    tested = 0
    forms = set()
    hits = 0
    for perm in permutations(range(5)):
        if not all(perm[perm[j]] == j for j in range(5)):
            continue
        if sum(perm[j] == j for j in range(5)) != 1:
            continue
        tested += 1
        H = (frame(p, perm)*Q).applyfunc(expand)
        if any(expand(x) != 0 for x in (H*p[4]).cross(p[perm[4]])):
            continue
        hits += 1
        # H 为射影对合；把三次式拉回，比较不同的方程而不仅是矩阵。
        f = Poly(cubic(q, *(H*Matrix([X, Y, Z]))), X, Y, Z, extension=True)
        forms.add(tuple(f.monic().terms()))
    assert tested == 15 and hits == len(forms) == expected
    print(f"r = {q}: {hits} reflections, {len(forms)} cubics")


if __name__ == '__main__':
    basic()
    for radius in [Rational(2, 3), Rational(4, 5), Rational(7, 5), Rational(3, 2)]:
        check(radius, 1)
    check(gold, 5)
