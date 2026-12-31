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

Builds on [[derivative-operator]].

## Sources

- [MIT 18.03 supplementary notes on operators](https://math.mit.edu/~jorloff/suppnotes/suppnotes03/o.pdf)
- [Wikipedia, Operational calculus (alternative source)](https://en.wikipedia.org/wiki/Operational_calculus)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the formulas of this page; they were checked by direct computation.
