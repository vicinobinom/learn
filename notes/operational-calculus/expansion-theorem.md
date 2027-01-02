# Heaviside expansion theorem

Let $Y,Z$ be polynomials, $\deg Y\le\deg Z$, and let the roots $p_k$ of $Z$ be simple and nonzero. Then, for $t>0$:

$$\frac{Y(p)}{Z(p)}1=\frac{Y(0)}{Z(0)}+\sum_k\frac{Y(p_k)}{p_k\,Z'(p_k)}e^{p_kt}.$$

The partial-fraction coefficients can be found by the cover-up rule.

## Example

$$\frac{1}{(p+I)(p+2I)}1=\frac12-e^{-t}+\frac12e^{-2t}.$$

## Counterexample

For $Z(p)=(p+I)^2$ the root is double and $Z'(-1)=0$, so the formula does not apply. The result is $1-e^{-t}-te^{-t}$.

## Conditions of validity

The formula is a partial-fraction expansion of $Y(s)/(s\,Z(s))$. It requires all of the following.

| Condition | If it fails | Example |
|---|---|---|
| $Y,Z$ polynomials with constant coefficients | partial fractions are not available | $Z(p)=\sqrt p$ is not covered |
| $\deg Y\le\deg Z$, so that $Y(s)/(s\,Z(s))\to0$ as $s\to\infty$ | the result is not an ordinary function alone | $p\,1=\delta$ |
| $Z(0)\neq0$ | $s=0$ is a multiple pole and a polynomial in $t$ appears | $\frac{1}{p}1=t$ |
| the roots of $Z$ are simple | terms $t^m e^{p_kt}$ appear | see the counterexample above |

Complex roots are allowed; with real coefficients they occur in conjugate pairs. The result is the response of a system at rest before $t=0$: other initial values add further terms.

For a root of multiplicity $m$, the expansion of $Y(s)/(s\,Z(s))$ contains $A_1/(s-p_k)+\dots+A_m/(s-p_k)^m$. The cover-up rule gives $A_m$ directly, but not $A_1,\dots,A_{m-1}$.

Builds on [[heaviside-operator]]; compare [[laplace-transform]].

## Sources

- [G. B. Gustafson, *Heaviside's Method with Laplace Examples*, University of Utah lecture notes](https://www.math.utah.edu/~gustafso/s2010/HeavisideCoverup2008.pdf)
- [Wikipedia, Heaviside cover-up method (alternative source)](https://en.wikipedia.org/wiki/Heaviside_cover-up_method)
- [J. Lützen, *Heaviside's operational calculus and the attempts to rigorise it*, Arch. Hist. Exact Sci. 21 (1979)](https://doi.org/10.1007/BF00330405)
- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the displayed formula of the theorem; it was checked numerically against the differential equation.

The sources on validity conditions were opened and read on 2027-01-01. The worked examples in the validity section, and its statements not found in those sources, rest on direct computation.
