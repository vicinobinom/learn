# Convolution

For continuous $f,g$ on $[0,\infty)$:

$$(f*g)(t)=\int_0^t f(\tau)\,g(t-\tau)\,d\tau.$$

It is commutative, and $\mathcal L\{f*g\}=F(s)\,G(s)$, see [[laplace-transform]].

## Examples

- $1*1=t$.
- $t*t=t^3/6$.

## Counterexample

The constant $1$ is not a unit for this product: $1*f=\int_0^t f$, which is integration.

Next: [[titchmarsh-theorem]].

## Sources

- [Pressbooks, Differential Equations, The Laplace Transform](https://pressbooks.pub/diffeqmathematica/chapter/chapter-7-the-laplace-transform/)
- [Wikipedia, Convolution quotient (alternative source)](https://en.wikipedia.org/wiki/Convolution_quotient)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.
