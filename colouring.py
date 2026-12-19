"""Check the collision bound for coloring a clopen partition.

Every numeric comparison is exact. Rows in an experiment stand for
ordered tuples of atoms and can have arbitrary positive integer weights.
The last experiment allows some tuples to repeat a coordinate cell.
"""
from itertools import product
from collections import Counter


def experiment(cells, q, k, forced, kind):
    domain = range(cells)
    if kind == 'orbit':
        rows = {(x, (x+1)%cells): 1 for x in domain}
        assert k == 2
    elif kind == 'linked':
        rows = {(x, (x+1)%cells, (x+2)%cells): 1+x%3 for x in domain}
        assert k == 3
    else:
        rows = {z: 1+sum(z)%3 for z in product(domain, repeat=k)}
    prefix = lambda z: tuple(i%2 for i in z)
    good = {z:w for z,w in rows.items()
            if len(set(z))==k and not set(z).intersection(forced)}
    assert good
    weight = sum(rows.values())
    bad = weight-sum(good.values())
    collision = sum(w*v for z,w in good.items() for y,v in good.items()
                    if not set(z).isdisjoint(y))
    slots = set(prefix(z) for z in rows)
    choices = tuple(product(range(q), repeat=k))
    size = q**k
    assert len(choices) == size
    dimension = len(slots)*size

    def errors(data, colors):
        observed = Counter()
        total = Counter()
        for z, w in data.items():
            h = prefix(z)
            word = tuple(colors[i] for i in z)
            observed[h,word] += w
            total[h] += w
        return [size*observed[h,word]-total[h] for h in slots for word in choices]

    sum_square = samples = sum_l1 = all_l1 = 0
    for palette in product(range(q),repeat=cells-len(forced)):
        free = iter(palette)
        colors = [forced[i] if i in forced else next(free) for i in domain]
        subset = errors(good,colors)
        full = errors(rows,colors)
        norm = sum(map(abs,subset))
        full_norm = sum(map(abs,full))
        assert full_norm <= norm + 2*size*bad
        sum_square += sum(t*t for t in subset)
        sum_l1 += norm
        all_l1 += full_norm
        samples += 1
    assert sum_square <= samples*size**2*collision
    assert sum_l1**2 <= samples*dimension*sum_square
    excess = max(0,all_l1-2*samples*size*bad)
    assert excess**2 <= samples**2 * size**2 * dimension*collision
    return samples,len(rows),sum_square == samples*size**2*collision


if __name__ == '__main__':
    samples = cases = tuples = 0
    for n in (4,5,6,7):
        for q in (2,3):
            for forced in ({},{0:q-1}):
                for k,kind in [(2,'orbit'),(3,'linked'),(2,'full')]:
                    tested,rows,_ = experiment(n,q,k,forced,kind)
                    samples += tested
                    tuples += rows
                    cases += 1
    print("laws and partitions",cases,"weighted rows",tuples)
    print("colorings and boundary checks", samples)
