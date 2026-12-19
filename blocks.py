"""Exact finite checks of the digit replacement bounds. Python standard library."""
from itertools import product


def counts(total, size):
    if size == 1:
        yield (total,)
    else:
        for i in range(total+1):
            for tail in counts(total-i, size-1):
                yield (i,)+tail


def reduce_to(a, n):
    step = len(a)//(1 << n)
    assert step*(1 << n) == len(a)
    return tuple(sum(a[i:i+step]) for i in range(0, len(a), step))


def D(a, j):
    b = reduce_to(a, j)
    return sum(abs(x-y) for x,y in zip(b[::2], b[1::2]))


def uniform(a, b, h):
    r = 1 << (h-b)
    return tuple(v for v in reduce_to(a, b) for _ in range(r))


def verify():
    mass = 3
    laws = tuple(counts(mass, 8))
    assert len(laws) == 120
    single = pairs = pairs_equal = mixtures = nonzero_tight = 0
    for b in range(3):
        for h in range(b+1,4):
            r = 1 << (h-b)
            data = []
            for a in laws:
                v = reduce_to(a,h)
                w = uniform(a,b,h)
                assert len(v) == len(w) and sum(w)==r*mass
                cost = sum(abs(x*r-y) for x,y in zip(v,w))
                bound = sum(D(a,j) for j in range(b+1,h+1))
                # cost/(2*r*mass) <= bound/(2*mass).
                assert cost<=r*bound
                nonzero_tight += int(cost==r*bound and cost>0)
                data.append((v,w,bound,cost))
                single += 1
            for (v,w,b1,c1),(x,y,b2,c2) in product(data,repeat=2):
                cost=sum(abs(v0*x0*r*r-w0*y0)
                         for v0,w0 in zip(v,w) for x0,y0 in zip(x,y))
                assert cost<=r*mass*(c1+c2)<=r*r*mass*(b1+b2)
                pairs += 1
                pairs_equal += int(cost==r*r*mass*(b1+b2))
    for a,b in product(laws, repeat=2):
        combo = tuple(x+2*y for x,y in zip(a,b))
        for j in range(1,4):
            assert D(combo,j)<=D(a,j)+2*D(b,j)
            tvnum=sum(abs(x-y) for x,y in zip(a,b))
            assert abs(D(a,j)-D(b,j))<=2*tvnum
            mixtures += 1
    print("one-law block tests",single,"nonzero equalities",nonzero_tight)
    print("two-law block tests",pairs,"equalities",pairs_equal)
    print("mixture and Lipschitz comparisons",mixtures)


if __name__=="__main__":
    verify()
