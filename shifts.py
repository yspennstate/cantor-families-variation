"""Translation graphs on cyclic groups. Requires Python 3.10 or later.

All comparisons are exact. We prescribe the residue modulo r as prefix
and run through every binary coloring of the group as the next digit.
For each nonzero t the prefix pair is determined by its first coordinate.
Discrepancy is recorded in units 1/(8*N) before division.
"""
from fractions import Fraction
from collections import Counter


def direct(word,n,r,t):
    bins=[0]*(4*r)
    for x in range(n):
        a=word>>x & 1
        b=word>>((x+t)%n) & 1
        bins[4*(x%r)+2*a+b]+=1
    return sum(abs(4*v-n//r) for v in bins)


def run(n,r):
    size=1<<n
    masks=[sum(1<<x for x in range(b,n,r)) for b in range(r)]
    m=n//r
    assert n%r==0 and n>=4
    moves=list(range(1,n))
    histogram=Counter()
    sums=[0]*n
    checked=0
    for word in range(size):
        peak=0
        for t in moves:
            other=((word>>t)|(word<<(n-t)))&(size-1)
            delta=0
            for mask in masks:
                a=(word&mask).bit_count()
                b=(other&mask).bit_count()
                c=(word&other&mask).bit_count()
                delta+=(abs(4*c-m)+abs(4*(a-c)-m)+abs(4*(b-c)-m)
                        +abs(4*(m-a-b+c)-m))
            if n<16 or word%61==0:
                assert delta==direct(word,n,r,t)
                checked+=1
            sums[t]+=delta
            peak=max(peak,delta)
        histogram[peak]+=1
    assert sum(histogram.values())==size
    for t in moves:
        # Two independent translated pairs share an atom exactly when
        # their first coordinates differ by an element of {0,t,-t}.
        overlap=Fraction(len({0,t,(-t)%n}),n)
        mean=Fraction(sums[t],size*8*n)
        assert mean**2<=r*overlap
    best=min(histogram)
    average=Fraction(sum(k*v for k,v in histogram.items()),size*8*n)
    print('N',n,'r',r,'colorings',size,'pairs',size*(n-1),'direct',checked)
    print('  minimum peak',Fraction(best,8*n),'attained',histogram[best],
          'mean peak',average)
    print('  histogram',' '.join(f'{Fraction(k,8*n)}={v}'
                                 for k,v in sorted(histogram.items())))
    return size,size*(n-1),checked


if __name__=='__main__':
    runs=[run(n,r) for n in (4,8,16) for r in (1,2)]
    print('totals',*map(sum,zip(*runs)))
