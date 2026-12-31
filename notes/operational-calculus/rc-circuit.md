# RC circuit

A resistor $R$ and a capacitor $C$ in series with a source $V$ switched on at $t=0$, initially uncharged:

$$RC\,v'+v=V\,u(t),\qquad v(t)=V\left(1-e^{-t/RC}\right).$$

## Example

With $R=10\ \mathrm{k\Omega}$, $C=100\ \mathrm{\mu F}$ and $V=5\ \mathrm V$: $RC=1\ \mathrm s$ and $v(1\,\mathrm s)\approx3.16\ \mathrm V$.

## Limit of the model

If the capacitor starts with a charge, $v(0)\neq0$ and the formula above does not hold.

Uses [[unit-step]] and [[initial-value-problems]].

## Sources

- [University of Rhode Island, ELE 314 handout on an RC circuit](https://www.ele.uri.edu/courses/ele314/handouts/YS03_Circuit_1a.pdf)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the single-resistor reduction of the formula; it follows from the equation and was checked numerically.
