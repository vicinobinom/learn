# Heaviside expansion theorem

Let $Y,Z$ be polynomials, $\deg Y\le\deg Z$, and let the roots $p_k$ of $Z$ be simple and nonzero. Then, for $t>0$:

$$\frac{Y(p)}{Z(p)}1=\frac{Y(0)}{Z(0)}+\sum_k\frac{Y(p_k)}{p_k\,Z'(p_k)}e^{p_kt}.$$

The partial-fraction coefficients can be found by the cover-up rule.

## Example

$$\frac{1}{(p+I)(p+2I)}1=\frac12-e^{-t}+\frac12e^{-2t}.$$

## Counterexample

For $Z(p)=(p+I)^2$ the root is double and $Z'(-1)=0$, so the formula does not apply. The result is $1-e^{-t}-te^{-t}$.

Builds on [[heaviside-operator]]; compare [[laplace-transform]].

## Sources

- [Wikipedia, Heaviside cover-up method (alternative source)](https://en.wikipedia.org/wiki/Heaviside_cover-up_method)
- [J. Lützen, *Heaviside's operational calculus and the attempts to rigorise it*, Arch. Hist. Exact Sci. 21 (1979)](https://doi.org/10.1007/BF00330405)
- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the displayed formula of the theorem; it was checked numerically against the differential equation.
