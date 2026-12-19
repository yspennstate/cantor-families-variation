"""Exact, finite checks of the variation envelope and its use on a simplex.

These checks illustrate the finite steps. No finite computation proves
the limiting topological selection statement.
"""
from heapq import heapify, heappop, heappush
from itertools import product
from math import comb


def rows(m, d):
    if d == 1:
        yield (m,)
        return
    for first in range(m+1):
        for suffix in rows(m-first,d-1):
            yield (first,)+suffix


def distance(x, y):
    # Variation in units of one particle.
    assert sum(x)==sum(y)
    return sum(max(u-v,0) for u,v in zip(x,y))


def edges(x):
    for i,u in enumerate(x):
        if not u:
            continue
        for j in range(len(x)):
            if j!=i:
                y = list(x)
                y[i] -= 1
                y[j] += 1
                yield tuple(y)


def moving_cost(cost):
    # One edge transfers a single particle. The shortest path between
    # distributions of m particles has exactly m*d_TV edges.
    queue = [(c,x) for x,c in cost.items()]
    heapify(queue)
    best = dict(cost)
    while queue:
        c,x = heappop(queue)
        if c > best[x]:
            continue
        for y in edges(x):
            if c+1 < best[y]:
                best[y] = c+1
                heappush(queue,(c+1,y))
    return best


def overlap_expansion(cost,x):
    # Condition on a retained submeasure of x, then refill the rest.
    # The same retained vector may lead to more than one completion.
    best = sum(x)
    for retained in product(*(range(z+1) for z in x)):
        lost = sum(x)-sum(retained)
        if lost>=best:
            continue
        for add in rows(lost,len(x)):
            y = tuple(a+b for a,b in zip(retained,add))
            best = min(best, cost[y]+lost)
    return best


def finite():
    sites = direct = relax = overlaps = 0
    for d,m in [(2,8),(3,5),(3,8),(4,4),(4,7),(5,5)]:
        states = list(rows(m,d))
        assert len(states)==comb(m+d-1,d-1)
        sites += len(states)
        dist = {(x,y):distance(x,y) for x in states for y in states}
        for j in range(9):
            def f(x):
                a = sum((j+3*i+1)*z*z + (j+2*i)**2*z for i,z in enumerate(x))
                return (a*a+7*j*a+11)%(m+1)
            cost = {x:f(x) for x in states}
            env = moving_cost(cost)
            assert moving_cost(env)==env
            for x in states:
                target = min(cost[y]+dist[x,y] for y in states)
                assert env[x]==target<=cost[x]
                direct += 1
                if m<=5:
                    assert overlap_expansion(cost,x)==target
                    overlaps += 1
                for y in states:
                    assert abs(env[x]-env[y])<=dist[x,y]
                    relax += 1
    print("grid points",sites,"envelope values",direct)
    print("overlap tests",overlaps,"ordered variation comparisons",relax)


def mix(data,weights):
    return tuple(sum(a*w for a,w in zip(col,weights)) for col in zip(*data))


def simplex():
    # Four parents, eight successors. Every pair of successors shares a
    # predecessor. All weights, including boundary weights, are tested.
    parents = [(6,1,1,0),(1,6,0,1),(1,0,6,1),(0,1,1,6)]
    children = [list(edges(x))[j] for x in parents for j in (0,3)]
    checked,strict = 0,0
    for denom in range(1,9):
        for weights in rows(denom,8):
            projected = [weights[i]+weights[i+1] for i in range(0,8,2)]
            old,new = mix(parents,projected),mix(children,weights)
            cost = distance(old,new)
            assert cost<=denom
            strict += cost<denom
            checked += 1
    print("mixture checks",checked,"strict inequalities",strict)


if __name__=="__main__":
    finite()
    simplex()
