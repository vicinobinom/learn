# Laplace transform

$$F(s)=\mathcal L\{f\}(s)=\int_0^\infty e^{-st}f(t)\,dt.$$

It is enough that $f$ be piecewise continuous and of exponential order, $|f(t)|\le Me^{ct}$; then $F(s)$ exists for $s>c$.

| $f(t)$ | $F(s)$ |
|---|---|
| $1$ | $1/s$ |
| $t^n$ | $n!/s^{n+1}$ |
| $e^{at}$ | $1/(s-a)$ |
| $\sin bt$ | $b/(s^2+b^2)$ |
| $\cos bt$ | $s/(s^2+b^2)$ |

The derivative becomes multiplication: $\mathcal L\{f'\}=sF(s)-f(0)$.

## Counterexample

$f(t)=e^{t^2}$ is not of exponential order and has no Laplace transform for any real $s$.

Used in [[initial-value-problems]]; related to [[convolution]].

## Sources

- [Pressbooks, Differential Equations, The Laplace Transform](https://pressbooks.pub/diffeqmathematica/chapter/chapter-7-the-laplace-transform/)
- [J. Lützen, *Heaviside's operational calculus and the attempts to rigorise it*, Arch. Hist. Exact Sci. 21 (1979)](https://doi.org/10.1007/BF00330405)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.
