"""原稿 68 的辅助核对；Python 3、SymPy、mpmath。不以有限试验代替一般证明。"""
import itertools
import math

import mpmath as mp
import sympy as sp


def identities():
    b1, b2, b3, d1, d2, d3, f1, f2, f3 = sp.symbols("b1:4 d1:4 f1:4")
    left = sp.Matrix([[d1*b2, d2*b2, d2*b3], [b1*f1, b1*f2, b3*f1],
                      [d1*f3, d3*f2, d3*f3]])
    right = sp.Matrix([[b2*b3, b1*b3, b1*b2], [d2*d3, d1*d3, d1*d2],
                       [f2*f3, f1*f3, f1*f2]])
    assert sp.expand(left.det() + right.det()) == 0
    x, b, e, l = sp.symbols("x b e l")
    j = 256*(l*l-l+1)**3/(l*l*(l-1)**2)
    assert sp.cancel(j.diff(l)/j - (l-2)*(2*l-1)*(l+1)/(l*(l-1)*(l*l-l+1))) == 0
    cubic = x*(x*x + b*x + e)
    assert sp.expand(cubic.diff(x)**2 - 4*cubic*(b+2*x) - (x*x-e)**2) == 0
    for n in range(2, 257):
        low = n & ~1
        first = next(d for d in range(1, n + 1)
                     if (math.comb(n + d, d) - 1 + d*n) % 2)
        assert first == low & -low
    print("Pascal determinant, logarithmic derivative, tangent identity, parity: OK")


def marked_conics():
    # 在上半卵形上 x = sin²(theta)，不变微分 dx/(2y) = dtheta/sqrt(lambda-x)。
    # 用积分独立定位四个标记，不使用正文反算式生成输入。
    mp.mp.dps = 55
    for lam in (mp.mpf("1.25"), 2, 3, 4, 7, 25):
        m = mp.mpf(1) / lam
        half = mp.ellipk(m)

        def abscissa(t):
            angle = mp.findroot(lambda a: mp.ellipf(a, m) - 2*t*half, mp.pi*t)
            return mp.sin(angle)**2

        a, u, v, w = (abscissa(mp.mpf(1)/d) for d in (4, 8, 6, 3))

        def conic(z):
            # y² = q(x)，q 由原三次式减去 (x-v)(x-w)(x-z) 得到。
            return (lam-v*w-(v+w)*z, v*w*z)

        def det(i, j):
            x, y = conic(i)
            X, Y = conic(j)
            return x*Y-y*X

        r = det(u, 0)*det(a, 1)/(det(u, 1)*det(a, 0))
        b = (r*r-1)**2/(4*r*r) - r - 1/r
        c = (b - mp.sqrt(b*b - 4))/2
        restored = 1/(1-c*c)
        assert abs(restored-lam) < mp.mpf("1e-45")
        print(f"lambda={lam}, marked cross-ratio={mp.nstr(r, 13)}")


def rational_products():
    # 系数向量视为 w/z 的多项式，逐层乘法并用有理数精确行消元。
    for m in range(5, 17):
        for r in (m + 1, 2*m):
            a = sp.Rational(1, r)
            basis = [{j: 1} for j in range(2, m-1)] + [{1: 1, m: a}, {m-1: 1, 0: a}]
            for d in (2, 3):
                rows = []
                for factors in itertools.combinations_with_replacement(basis, d):
                    poly = {0: 1}
                    for factor in factors:
                        out = {}
                        for i, x in poly.items():
                            for j, y in factor.items():
                                out[i+j] = out.get(i+j, 0) + x*y
                        poly = out
                    rows.append([poly.get(j, 0) for j in range(m*d+1)])
                mat = sp.Matrix(rows)
                if d == 2:
                    assert mat[:, 1] == mat[:, -2] and mat.rank() == 2*m
                else:
                    assert mat.rank() == 3*m+1
    print("Rational models: M=5..16, two parameters each, products of degrees 2, 3: OK")


if __name__ == "__main__":
    identities()
    marked_conics()
    rational_products()
