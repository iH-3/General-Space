from functools import lru_cache
from itertools import product, combinations, combinations_with_replacement

@lru_cache(None)
def divides(exponents, factors):
    # Does a monomial with these factors divide the target monomial?
    if not factors:
        return True
    q = factors[-1]
    for j, e in enumerate(exponents):
        if e >= q:
            rest = exponents[:j] + (e - q,) + exponents[j + 1:]
            if divides(tuple(sorted(rest)), factors[:-1]):
                return True
    return False

def verify(p):
    powers = (1, p, p*p)
    rows = [w for n in range(3)
            for w in combinations_with_replacement(powers, n)]
    matrices = list(product(rows, repeat=2))

    def tails(row):
        return tuple(sum(x for x in row if x >= q) for q in powers)

    def leq(b, a):
        return all(x <= y for i in range(2)
                   for x, y in zip(tails(b[i]), tails(a[i])))

    def covers(a, b):
        return all(divides(a[i], b[i]) for i in range(2))

    # Each bit represents one independent-variable witness m_a.
    direct, predicted = {}, {}
    for b in matrices:
        direct[b] = sum(1 << j for j,a in enumerate(matrices) if covers(a,b))
        predicted[b] = sum(1 << j for j,a in enumerate(matrices) if leq(b,a))
    signatures = {}
    count = 0
    for n in range(3):
        for D in combinations(matrices,n):
            actual = expected = 0
            for b in D:
                actual |= direct[b]
                expected |= predicted[b]
            assert actual == expected, (p,D)
            reduced = tuple(a for a in D if not any(
                b != a and leq(b,a) for b in D))
            assert signatures.setdefault(actual,reduced) == reduced
            count += len(matrices)

    floors = 0
    for n in (1,2,3):
        for e in combinations_with_replacement(range(13),n):
            for b in rows:
                test = all(t <= q*sum(x//q for x in e)
                           for q,t in zip(powers,tails(b)))
                assert divides(e,b) == test, (p,e,b)
                floors += 1
    print(p,count,len(signatures),floors)

for p in (2,3,5):
    verify(p)
