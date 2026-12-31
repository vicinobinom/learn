# Heaviside operator p

Heaviside wrote $p=\dfrac{d}{dt}$ and read $\dfrac1p$ as integration from $0$. Acting on the [[unit-step]], for $t>0$:

$$\frac{1}{p^n}1=\frac{t^n}{n!}.$$

Expanding in powers of $1/p$:

$$\frac{p}{p-aI}1=\sum_{n\ge0}\frac{a^n}{p^n}1=e^{at}.$$

## Examples

- $\dfrac{1}{p}1=t$ and $\dfrac{1}{p^2}1=\dfrac{t^2}{2}$.
- $\dfrac{1}{p-aI}1=\dfrac{e^{at}-1}{a}$ for $a\neq0$.

## Counterexample

$p$ and $1/p$ do not commute on functions with $f(0)\neq0$: $\dfrac1p\,p\,f=f-f(0)$.

Next: [[expansion-theorem]].

## Sources

- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)
- [J. Lützen, *Heaviside's operational calculus and the attempts to rigorise it*, Arch. Hist. Exact Sci. 21 (1979)](https://doi.org/10.1007/BF00330405)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the last two formulas and the counterexample; they were checked by direct computation.
