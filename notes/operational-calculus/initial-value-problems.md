# Initial value problems

The transform turns a linear equation with constant coefficients into an algebraic one.

## Example

$$y''+3y'+2y=1,\quad y(0)=y'(0)=0.$$

$$Y(s)=\frac{1}{s(s+1)(s+2)}=\frac{1/2}{s}-\frac{1}{s+1}+\frac{1/2}{s+2},$$

$$y(t)=\frac12-e^{-t}+\frac12e^{-2t}.$$

It agrees with the result of the [[expansion-theorem]].

## Counterexample

For $y'=y^2$ the transform of $y^2$ is not $Y(s)^2$, so the method does not reduce the equation to algebra.

Uses [[laplace-transform]].

## Sources

- [Pressbooks, Differential Equations, The Laplace Transform](https://pressbooks.pub/diffeqmathematica/chapter/chapter-7-the-laplace-transform/)
- [Wikipedia, Heaviside cover-up method (alternative source)](https://en.wikipedia.org/wiki/Heaviside_cover-up_method)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the worked example; it was checked numerically.
