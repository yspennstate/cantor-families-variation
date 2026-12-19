"""A finite check of the reserve schedule in the Cantor construction."""
from itertools import combinations, product
from math import prod


def first_free(n, *forbidden):
    return next(j for j in range(n) if j not in forbidden)


def local():
    good = bad = 0
    for m in range(3, 10):
        for active, reserved, upcoming in product(range(m), repeat=3):
            if reserved == active:
                continue
            options = set(range(m)) - {active, reserved, upcoming}
            if options:
                assert first_free(m,active,reserved,upcoming) in options
                good += 1
            else:
                assert m==3 and len({active,reserved,upcoming})==3
                bad += 1
    assert bad==6
    print("admissible local transitions",good)
    print("obstructions with three labels for this rule",bad)


def witnesses(shape, round_number, parent, twin, label, family):
    # An example of thresholds only known at the time of reservation.
    return (1+((103*(1+twin)*(label+1)+13*round_number+
                  (family+3)*(parent+2))%41)+round_number*shape[parent])


def schedule(shape, generation):
    domain = tuple(range(len(shape)))
    assignments = list(product(*(range(k) for k in shape)))
    for i in domain:
        assert shape[i]>=4
    # A subset of parents may be carrying the preceding generation.
    # All first activations avoid the incoming last labels.
    reserved = {i:shape[i]-1 for i in domain if i%2==0}
    next_service = {(i,b,f):0 for i in reserved for b in (0,1)
                    for f in range(1,generation)}
    records = 0
    tested = 0
    earliest = {}
    N = 1
    first_all = None
    separated = [set() for _ in domain]
    for t, row in enumerate(assignments):
        assert all(row[i]!=z for i,z in reserved.items())
        if t+1 == len(assignments):
            # An untouched cell in this zone will be split in the next
            # generation. Its first reserve is in that prearranged split.
            future = {i:first_free(shape[i],row[i],reserved.get(i)) for i in domain}
            assert all(future[i] in separated[i] for i in domain)
        else:
            upcoming = assignments[t+1]
            future = {i:first_free(shape[i],row[i],reserved.get(i),upcoming[i])
                      for i in domain}
        service = {(i,b,f):witnesses(shape,t,i,b,future[i],f) for i in domain
                   for b in (0,1) for f in range(1,generation+1)}
        newN = max(N+1,max(service.values()))
        if first_all is None:
            first_all = newN
        for key,threshold in next_service.items():
            i,b,f = key
            assert i in reserved and threshold<=N<newN
            if t>0:
                assert earliest.get(key,first_all)==N
                earliest[key] = newN
                records += newN-N
            tested += 1
        for i in domain:
            blocked = {row[i],reserved.get(i)}
            assert future[i] not in blocked
            separated[i].add(row[i])
        reserved,next_service,N = future,service,newN
    assert all(len(separated[i])==shape[i] for i in domain)
    assert len(earliest)==2*generation*len(shape)
    assert all(finish==N for finish in earliest.values())
    assert records==len(earliest)*(N-first_all)
    assert max(next_service.values())<=N
    # Each designated subcell is now under a distinct new spatial parent.
    # Choose the next first active label independently at each such parent.
    for incoming in range(4):
        assert first_free(4,incoming)!=incoming
    return len(assignments),tested,records


def covering(parents,arity,labels):
    # Construct a shorter list. It is enough that all prescribed partial
    # assignments occur on every set of at most arity distinct parents.
    coords = list(combinations(range(parents),arity))
    symbols = list(product(range(labels),repeat=arity))
    needed = {(c,s) for c in coords for s in symbols}
    complete = len(needed)
    selected = []
    while needed:
        c, q = min(needed)
        row = [None]*parents
        for i,z in zip(c,q):
            row[i] = z
        for i in range(parents):
            if row[i] is not None:
                continue
            # Maximize the number of newly complete prescriptions covered.
            scores = [0]*labels
            for j in coords:
                if i in j and all(x==i or row[x] is not None for x in j):
                    for s in range(labels):
                        packet = tuple(s if x==i else row[x] for x in j)
                        scores[s] += (j,packet) in needed
            row[i] = scores.index(max(scores))
        selected.append(tuple(row))
        for j in coords:
            needed.discard((j,tuple(row[i] for i in j)))
        assert (c,q) not in needed
    checks = 0
    for k in range(1,arity+1):
        for choice in combinations(range(parents),k):
            seen = {tuple(w[j] for j in choice) for w in selected}
            assert len(seen)==labels**k
            checks += len(seen)
    print("parents",parents,"arity",arity,"labels",labels,
          "all assignments",labels**parents,"used",len(selected),
          "maximal prescriptions",complete,"checks",checks)


if __name__=='__main__':
    local()
    totals = [0,0,0]
    for shape in [(4,), (4,5), (4,5,6), (6,5,4,4), (4,4,4,4,4)]:
        for r in range(1,4):
            data = schedule(shape,r)
            assert data[0] == prod(shape)
            for i,k in enumerate(data):
                totals[i] += k
    print("rounds, intervals, indexed witnesses",*totals)
    for spec in ((4,2,4),(5,2,5),(6,3,4),(8,2,4),(8,3,4)):
        covering(*spec)
