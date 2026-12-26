"""Compare zeta waves to the dial, offline. Optionally pass a two-column LMFDB table."""
import sys
from pathlib import Path
import numpy as np
from build import GAMMA, weight


def scores(heights):
    zeros = .5 + 1j * np.asarray(heights)
    def psi(x):
        return (x - np.log(2*np.pi) - np.log1p(-x**-2)/2
                - 2*np.real((x**zeros/zeros).sum()))
    boundaries = np.array([psi(x+.5) for x in range(1,200)])
    return np.diff(boundaries)/np.log(np.arange(2,200))


def experiment(heights):
    values = scores(heights)
    misses = [n for n,s in enumerate(values,2) if (s>.75) != (weight(n)==1)]
    print(f'{len(heights)} zero pairs · {len(misses)} mistakes at threshold 0.75')
    print(' n    waves    exact')
    for n in [7,49,71,80,125]:
        print(f'{n:3}  {values[n-2]: .4f}  {weight(n):.4f}')


if __name__=='__main__':
    experiment(GAMMA)
    if len(sys.argv)>1:
        data = np.loadtxt(Path(sys.argv[1]),ndmin=2)
        if (data.shape[1] != 2 or len(data)<6
            or not np.array_equal(data[:,0],np.arange(1,len(data)+1))
            or not np.allclose(data[:6,1],GAMMA)
            or not np.all(np.diff(data[:,1])>0)):
            raise ValueError('Expected consecutive index and positive zero height, starting at index 1')
        experiment(data[:,1])
