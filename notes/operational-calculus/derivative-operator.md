# The operator D

Let $D=\dfrac{d}{dx}$ act on the space $C^\infty(\mathbb R)$. It is linear, and polynomials in $D$ with constant coefficients add and compose like ordinary polynomials:

$$(D-I)(D-2I)=D^2-3D+2I=(D-2I)(D-I),$$

where $I$ is the identity operator.

## Composition as a product

Let $V=C^\infty(\mathbb R)$ and let $\mathcal L(V)$ be the set of linear operators $V\to V$. The product of $A,B\in\mathcal L(V)$ is composition, $(AB)f=A(Bf)$. For all $A,B,C\in\mathcal L(V)$ and $\lambda\in\mathbb R$:

| Property | Statement |
|---|---|
| Closure | $AB\in\mathcal L(V)$ |
| Associativity | $(AB)C=A(BC)$ |
| Identity | $IA=AI=A$ |
| Distributivity on the left | $A(B+C)=AB+AC$ |
| Distributivity on the right | $(A+B)C=AC+BC$ |
| Compatibility with scalars | $\lambda(AB)=(\lambda A)B=A(\lambda B)$ |

With addition and scalar multiplication, this makes $\mathcal L(V)$ a **unital associative algebra** over $\mathbb R$: a vector space that is also a ring with identity. The product is not commutative in general.

The polynomials in $D$, with $D^0=I$, form a commutative subalgebra $\mathbb R[D]$, isomorphic to the polynomial algebra $\mathbb R[X]$ through $X\mapsto D$.

## Examples

- $(D^2-3D+2I)e^{x}=0$ and $(D^2-3D+2I)e^{2x}=0$.
- $(D-I)x^2=2x-x^2$.
- $(D+I)(D-I)=D^2-I$.

## Counterexamples

- **Commutativity.** Let $(Mf)(x)=x\,f(x)$. Then $DM-MD=I$.
- **Zero divisors.** Let $(Ef)(x)=f(0)$. Then $D\neq0$ and $E\neq0$, but $DE=0$, while $ED\neq0$. So $\mathcal L(V)$ has zero divisors, unlike $\mathbb R[D]$.
- **Linearity is needed.** Let $Sf=f^2$, which is not linear. In general $S(B+C)\neq SB+SC$.

Next: [[inverse-operators]] and [[exponential-shift]].

## Sources

- [R. Sharipov, Course of linear algebra and multidimensional geometry](https://arxiv.org/pdf/math/0405323)
- [Encyclopedia of Mathematics, Weyl algebra](https://encyclopediaofmath.org/wiki/Weyl_algebra)
- [MIT 18.03 supplementary notes on operators](https://math.mit.edu/~jorloff/suppnotes/suppnotes03/o.pdf)

Checked on 2026-12-31 through web search excerpts only; the pages themselves could not be opened.

Not confirmed in a source text: the isomorphism $\mathbb R[D]\cong\mathbb R[X]$ and the last two counterexamples.
