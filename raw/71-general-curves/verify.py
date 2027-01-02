"""原稿 71 的有限核验。Python 3.10+，需 SymPy。任意参数的结论由正文证明。"""
from math import comb
from itertools import combinations_with_replacement
from sympy import QQ, groebner, reduced, symbols


def rank_mod(rows, p):
    """在 F_p 消元。行用 {列号: 系数} 存储，列号可以是很大的次数。"""
    pivots = {}
    for row in rows:
        v = {i: c % p for i, c in row.items() if c % p}
        while v:
            j = max(v)
            a = v[j]
            if j not in pivots:
                pivots[j] = {i: c * pow(a, -1, p) % p for i, c in v.items()}
                break
            for i, c in pivots[j].items():
                v[i] = (v.get(i, 0) - a * c) % p
                if not v[i]:
                    del v[i]
    return len(pivots)


def product(f, g, p, length=None):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            if length is None or i + j < length:
                h[i+j] = (h.get(i+j, 0) + a*b) % p
    return {i: c for i, c in h.items() if c}


def splitting(p, e, length):
    phi = {e: p-1, e+1: 1, e+3: 1}
    basis = []
    for i in range(length):
        q, r = divmod(i, e)
        v = {r: 1}
        for _ in range(q):
            v = product(v, phi, p, length)
        basis.append(v)
    assert rank_mod(basis, p) == length
    # 每一剩余类是一条链，末项乘 t 后为零。投影到链 0 因而是模态射。
    for i, v in enumerate(basis):
        target = basis[i+e] if i+e < length else {}
        assert product(v, phi, p, length) == target
    assert len(basis[::e]) == (length+e-1)//e


def duality(p, n):
    coeffs = [(-1)**(n-j) * comb(n, j) % p for j in range(n+1)]
    # 直接展开 sum_j c_j (1+u)^(n-j) (1+v)^j 的系数矩阵。
    rows = []
    for a in range(n+1):
        row = {}
        for b in range(n+1):
            z = sum(c * comb(n-j, a) * comb(j, b) for j, c in enumerate(coeffs))
            row[b] = z % p
        rows.append(row)
        full = rank_mod(rows, p) == a+1
        assert full == all(coeffs[:a+1])
    h = n+1
    while h % p == 0:
        h //= p
    assert all(coeffs) == (h < p)

    def quadratic_rank(coords):
        return rank_mod([product(f, g, p)
                         for f, g in combinations_with_replacement(coords, 2)], p)

    x = [{i: 1} for i in range(n+1)]
    assert quadratic_rank(x) == 2*n+1
    N = p
    while N <= 2*n:
        N *= p
    count = 0
    for j, c in enumerate(coeffs):
        if c:
            continue
        y = [v.copy() for v in x]
        y[j][N] = 1
        # Hasse 行向量在 t=1 处的独立性，另检验新增项的前 n 阶。
        assert all(comb(N, a) % p == 0 for a in range(1, n+1))
        jets = [{i: sum(b*comb(q, a) for q, b in v.items())
                 for i, v in enumerate(y)} for a in range(n+1)]
        assert rank_mod(jets, p) == n+1
        assert quadratic_rank(y) >= 3*n > 2*n+1
        count += 1
    return count


x, y, z, w = symbols("X Y Z W")


def basis(gens):
    return groebner(gens, x, y, z, order="lex", domain=QQ)


def intersect(I, J):
    """消去辅助变量，得到 I 与 J 之交。"""
    G = groebner([w*f for f in I] + [(1-w)*g for g in J],
                 w, x, y, z, order="lex", domain=QQ)
    return [f for f in G if not f.has(w)]


def colon(I, q):
    quotient = []
    for f in intersect(I, [q]):
        coeff, rem = reduced(f, [q], x, y, z, domain=QQ)
        assert rem == 0
        quotient.append(coeff[0])
    return basis(quotient)


def monomial_dimension(I, d):
    """只对单项式理想计数其次数 d 分量。"""
    G = basis(I)
    assert all(len(poly.terms()) == 1 for poly in G.polys)
    return sum(G.reduce(x**i*y**j*z**(d-i-j))[1] == 0
               for i in range(d+1) for j in range(d+1-i))


def residual(d, e):
    F, q = y**(d-1)*z - x**d, y**e
    D = [x, y**(e+1)]
    Z = [F, q]
    assert basis(D).reduce(F)[1] == 0
    assert colon(D, q) == basis([x, y])
    assert monomial_dimension(Z, e) == 1
    # I_Z 和 I_D 都是单项式理想，故可以逐个计数次数 d 的单项式。
    assert monomial_dimension(intersect(Z, D), d) == 1 + monomial_dimension([x, y], d-e)
    H = x**(d-e) + z**(d-e)
    assert colon([F, q*H], q) == basis([F, H])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("请勿用 -O 关闭断言")
    a = b = c = d = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 6):
            for length in range(1, 20):
                splitting(p, e, length)
                a += 1
        for n in range(1, 15):
            c += duality(p, n)
            b += 1
    for degree in range(3, 7):
        for e in range(1, degree-1):
            residual(degree, e)
            d += 1
    print(f"模分裂 {a} 组，密切配对 {b} 组，缺项反例 {c} 组，剩余插值 {d} 组，全部通过。")
