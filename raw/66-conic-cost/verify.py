"""原稿 66：有限域核对。Python 3.10+，仅用标准库。"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


class Plane:
    """q 为素数或 4。四元域用 2 表示 u，u² = u + 1。"""

    def __init__(self, q):
        self.q = q
        self.K = range(q)
        self.points = [v for v in product(self.K, repeat=3) if v == self.norm(v)]
        self.params = [(1, t) for t in self.K] + [(0, 1)]

    def add(self, a, b):
        return a ^ b if self.q == 4 else (a + b) % self.q

    def sub(self, a, b):
        return a ^ b if self.q == 4 else (a - b) % self.q

    def mul(self, a, b):
        if self.q != 4:
            return a * b % self.q
        c = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
        return c ^ 7 if c & 4 else c

    def norm(self, v):
        for a in v:
            if a:
                r = next(i for i in self.K if self.mul(a, i) == 1)
                return tuple(self.mul(r, b) for b in v)
        return None

    def cross(self, v, w):
        m = self.mul
        return self.norm(tuple(self.sub(m(v[i-2], w[i-1]), m(v[i-1], w[i-2]))
                               for i in range(3)))

    def inc(self, v, w):
        z = 0
        for a, b in zip(v, w):
            z = self.add(z, self.mul(a, b))
        return not z

    def five(self):
        # 点、线用同一张坐标表。额外的 -1 行和列传递退化的叉积。
        q, pts = self.q, self.points
        ids = {v: i for i, v in enumerate(pts)}
        n = len(pts)
        cross = [[ids.get(self.cross(v, w), -1) for w in pts] + [-1]
                 for v in pts] + [[-1] * (n + 1)]
        off = [[not self.inc(v, w) for w in pts] + [False]
               for v in pts] + [[False] * (n + 1)]
        A = ids[0, 0, 1]
        test = [ids[1, 0, 0], ids[0, 1, 0], ids[1, 1, 0]]
        count = 0
        for V, O, D in product(range(n), repeat=3):
            C = cross[V][O]
            R = cross[A][C]
            ok = off[A][V] and off[A][D] and off[C][D]
            triples = [(cross[i][V], cross[i][D]) for i in test]
            (l, a), (m, b), (h, c) = triples
            for J in range(n):
                good = ok and off[J][D] and off[J][O] and off[J][R]
                x = cross[l][cross[O][cross[a][J]]]
                y = cross[m][cross[O][cross[b][J]]]
                z = cross[h][cross[O][cross[c][J]]]
                assert good == off[cross[x][y]][z], (V, O, D, J)
                count += good
        assert count == q*q*(q*q-q)*((q+1)*(q*q-q)+(q*q-1)*(q-1)**2)
        print(f'F{q}: {count} / {n**4} labelled diagrams')

    def costs(self):
        # 固定 Q，枚举 T 的秩二矩阵，首列归一。只对 q <= 5 运行。
        q, m, add, sub = self.q, self.mul, self.add, self.sub
        I = range(q + 1)
        Q = [(m(s, s), m(s, w), m(w, w)) for s, w in self.params]
        pencils = [[self.norm((m(w, b), sub(0, add(m(s, b), m(w, a))), m(s, a)))
                    for a, b in self.params] for s, w in self.params]
        counts = Counter()
        self.solutions = {}
        for u, v in product(self.points, product(self.K, repeat=3)):
            A = self.cross(u, v)
            if A is None:
                continue
            T = [self.norm(tuple(add(m(a, x), m(b, y)) for x, y in zip(u, v)))
                 for a, b in self.params]
            hits = [(i, j) for i in I for j in I if self.inc(T[i], pencils[i][j])]
            central = any(all((i, j) in hits for i in I) for j in I)
            edges = [{i, j} for i, j in hits if pencils[i][j] != A]
            if central:
                d = 5 if any(T[i] == Q[i] for i in I) else 6
            elif any(e.isdisjoint(f) for e, f in combinations(edges, 2)):
                d = 6
            elif q == 2 and any(T[i] == Q[j] and T[j] == Q[i]
                                 for i, j in combinations(I, 2)):
                d = 8
            else:
                d = 7
            self.solutions[u, v] = d
            counts[d] += 1
        assert sum(counts.values()) == len(self.points)*(q**3-q)
        assert counts[5] == q*(q+1)**2//2
        row = [counts[i] for i in range(5, 9)]
        print(f'F{q}: prescribed input maps {row}')
        return row


def generic_binary(solutions):
    """固定 T=[1:t:0]，直接枚举 F₂(t) 上的程序，不调用分类判据。
    多项式用系数位串表示；五步后的每个状态再尝试一条动线和一次交。
    """
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a <<= 1
            b >>= 1
        return r

    def div(a, b):
        r = 0
        while a and a.bit_length() >= b.bit_length():
            z = a.bit_length() - b.bit_length()
            a ^= b << z
            r ^= 1 << z
        return r, a

    def gcd(a, b):
        while b:
            a, b = b, div(a, b)[1]
        return a

    @lru_cache(None)
    def cross(p, q):
        r = tuple(mul(p[i-2], q[i-1]) ^ mul(p[i-1], q[i-2]) for i in range(3))
        g = gcd(gcd(*r[:2]), r[2])
        return r if g <= 1 else tuple(div(x, g)[0] for x in r)

    constants = tuple(product(range(2), repeat=3))[1:]

    @lru_cache(None)
    def moves(objects):
        pairs = list(product(objects, constants)) + list(combinations(objects, 2))
        return {v for x, y in pairs if max(v := cross(x, y)) > 1}

    goals = {p for p in product(range(1, 8), repeat=3)
             if len(set(p)) == 3 and p[0] ^ p[1] ^ p[2]}
    assert len(goals) == 168
    states = {(((1, 2, 0),), ())}
    found = {}

    def record(p, d):
        if p in goals:
            found[p] = min(d, found.get(p, d))

    for d in range(1, 7):
        nxt = set()
        for pts, lines in states:
            for p in moves(lines) - set(pts):
                record(p, d)
                if d < 6:
                    nxt.add((tuple(sorted(pts + (p,))), lines))
            for line in moves(pts) - set(lines):
                if d < 6:
                    nxt.add((pts, tuple(sorted(lines + (line,)))))
                else:
                    for other in lines:
                        record(cross(line, other), 7)
        states = nxt
    # 逐一换到标准目标：目标系数矩阵将标准基的坐标送到给定坐标。
    # 其逆作用于固定输入的两列，得到 costs() 中的一组输入。
    for p in goals:
        inverse = {tuple((row & j).bit_count() % 2 for row in p):
                   tuple((j >> i) & 1 for i in range(3))
                   for j in range(8)}
        uv = (inverse[1, 0, 0], inverse[0, 1, 0])
        assert found.get(p, 8) == solutions[uv], (p, uv)
    counts = Counter(found.values())
    row = [counts[i] for i in (5, 6, 7)] + [len(goals - set(found))]
    print(f'F2(t): 5, 6, 7, >7 gates: {row}')
    return row


if __name__ == '__main__':
    for size in (2, 3, 4, 5, 7):
        plane = Plane(size)
        plane.five()
        if size <= 5:
            costs = plane.costs()
            if size == 2:
                assert generic_binary(plane.solutions) == [4 * n for n in costs]
