# Inverse operators

$D$ is not injective, since $D1=0$. An "inverse" must therefore fix a condition. With $Jf(x)=\int_0^x f(t)\,dt$:

$$DJf=f,\qquad JDf=f-f(0).$$

With the initial value zero, the solution of $(D-aI)y=f$ is

$$\frac{1}{D-aI}f=e^{ax}\int_0^x e^{-at}f(t)\,dt.$$

On a polynomial, a formal series in $D$ terminates and gives one particular solution:

$$\frac{1}{I-D}x^2=(I+D+D^2+\dots)x^2=x^2+2x+2.$$

## Examples

- $\dfrac{1}{D-I}1=e^x-1$.
- $(I-D)(x^2+2x+2)=x^2$.

## Counterexample

On $f=e^x$ every term of $(I+D+D^2+\dots)f$ equals $e^x$, so the series diverges.

## Conditions for the series

- **Bounded operators.** If $A$ is a bounded linear operator on a [[banach-space]] and $\|A\|<1$, then $(I-A)^{-1}=\sum_{n\ge0}A^n$. The condition is sufficient, not necessary.
- **The operator $D$.** The result above does not justify $\sum D^n$, since $D$ is not a bounded operator on a Banach space here. The series must be examined on each function: it terminates on polynomials, and on $e^{\lambda x}$ it converges exactly when $|\lambda|<1$. For instance, $\sum_{n\ge0}D^ne^{x/2}=2e^{x/2}$.
- **The integration operator $J$.** On $L^2[0,1]$ its spectral radius is zero, so $\sum(aJ)^n$ converges for every $a$.

Builds on [[derivative-operator]].

## Sources

- [Encyclopedia of Mathematics, Neumann series](https://encyclopediaofmath.org/wiki/Neumann_series)
- [Wikipedia, Volterra operator (alternative source)](https://en.wikipedia.org/wiki/Volterra_operator)
- [V. Lomadze, *An elementary purely algebraic approach to generalized functions and operational calculus*, arXiv:1605.02050 (2016)](https://arxiv.org/pdf/1605.02050)
- [MIT 18.03 supplementary notes on operators](https://math.mit.edu/~jorloff/suppnotes/suppnotes03/o.pdf)
- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the formulas of this page; they were checked by direct computation.

The sources on validity conditions were opened and read on 2027-01-01. The worked examples in the validity section, and its statements not found in those sources, rest on direct computation.
