# Banach space

A **Banach space** is a vector space over $\mathbb R$ or $\mathbb C$ with a norm in which it is complete: every Cauchy sequence converges to an element of the space.

A linear operator $A$ is **bounded** if there is $M$ with $\|Af\|\le M\|f\|$ for every $f$; the least such $M$ is $\|A\|$.

## Examples

- $\mathbb R^n$ with the Euclidean norm.
- $C[0,1]$, the continuous functions, with $\|f\|=\max|f|$.
- $\ell^2$, the sequences with $\sum|x_n|^2<\infty$.

## Counterexamples

- **Not complete.** The polynomials on $[0,1]$ with the maximum norm: the partial sums of $e^x$ converge to a function that is not a polynomial.
- **Unbounded operator.** On the same polynomials, $\|x^n\|=1$ but $\|Dx^n\|=n$, so $D$ is not bounded.

Used in the conditions of [[inverse-operators]].

## Sources

- [Encyclopedia of Mathematics, Banach space](https://encyclopediaofmath.org/wiki/Banach_space)

Opened and read on 2027-01-01. The counterexamples are not from this source; they rest on direct computation.
