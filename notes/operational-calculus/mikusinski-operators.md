# Mikusiński operators

Since [[convolution]] gives a commutative ring without zero divisors ([[titchmarsh-theorem]]), it has a field of fractions, in the same way that $\mathbb Q$ comes from $\mathbb Z$. Its elements are convolution quotients.

Let $l=\{1\}$ be the integration operator and $s=1/l$. For a function $f$ with continuous derivative:

$$\{f'\}=s\{f\}-f(0)\,I,\qquad \frac{1}{s-aI}=\{e^{at}\}.$$

The unit $I$ of the field plays the role of the Dirac delta.

## Examples

- $1/s=\{1\}$ and $1/s^2=\{t\}$.
- $y'-ay=0,\ y(0)=1$ gives $(s-aI)y=I$, so $y=\{e^{at}\}$.

## Counterexample

$s$ is not a function: there is no continuous $g$ with $g*\{1\}*f=f$ for every continuous $f$.

## Sources

- [Wikipedia, Convolution quotient (alternative source)](https://en.wikipedia.org/wiki/Convolution_quotient)
- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the formulas for $s$; they agree with the Laplace rules.
