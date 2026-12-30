# One computation in the cyclic example

This is the example from §2.3 of [clean-6](../archive/clean-6/main.tex). Let $\mu(a)=g$ generate the cyclic group of order four and take level two.

## What we can compute

Each finite word is isolated at this level. For $n\ge4$ we have
$$
                  D(a^{n!})=\{1\},\qquad D(a^\omega)=M.
$$
The second equality follows by insertion and multiplication below. This distinction matters even if we can ask for a word's image under **any** finite morphism. Suppose an algorithm using only such queries returns the exact set $D(u)$ for every profinite input $u$. On $a^\omega$ it would inspect only finitely many of those images before halting. A sufficiently late $a^{n!}$ gives the same answers to all those queries. This rules out such pointwise evaluation from that form of access. The same argument applies to the family after the first round in clean-6, using the set $\{1,g\}$.

Our input is a morphism and a level. We ask which pairs occur *somewhere*. For example, does $(1,\{1,g\})$ occur? There is no profinite word in the input.

## A positive test using finite products

Write $x=(g,\{g\})$ for the letter value and $e=x^4=(1,\{1\})$ for the unit. To insert $g$ into $\{1\}$ starting from $e$ at level two, we have to find a word of image $g$ with an occurrence of $e$ above it at level one. While looking for $e$, forbid strict insertion into $\{1\}$ in the original pair. All powers of $x$ are still available by multiplication.

The reversed question now uses pairs $(m,K)$ where $K$ is a set of the old pairs. We need $m=g$ and $e\in K$. The letter gives $(g,\{x\})$ and the unit is $(1,\{e\})$.

* At level one the two words in an insertion can be chosen independently. Insert $x^3$ into $\{e\}$ starting at this new unit. The unit remains available even when insertion into $\{e\}$ is forbidden. The other test succeeds because $x^3$ is a letter product in the original restricted problem. This gives $(1,\{e,x^3\})$.
* Multiply by the letter on the left. We obtain
  $$
             (g,\{x\})(1,\{e,x^3\})=(g,\{x,e\}).
  $$
  This is a positive answer to the reversed question.
* The original insertion therefore gives $(1,\{1,g\})$. Cubing gives $(1,M)$.

For the proof one can name the witnesses. At level one the extra possibility is $a^3$ above $\varepsilon$. Multiplication by $a$ places $a^4$ above $a$. At level two the insertion then lies at $(a^4)^\omega=a^\omega$. The three factors in the cube have that same first word. The finite calculation never evaluated a function at $a^\omega$.

## Why one set will not always do

Start at level three with $(s,F)$. After one reversal we ask about $(m,K)$ at level two with $(s,F)\in K$. To build $K$, consider an insertion from a pair $(m_0,K_0)$, where $K_0^2=K_0$. The middle value is itself a pair $(s',F')$ in the restricted original problem. After reversal the word carrying $(s',F')$ is the **lower** word. We must retain that pair while gathering a set $J$ of upper pairs containing $(m_0,K_0)$. Thus a value now has the form $((s',F'),J)$. The two sets $F'$ and $J$ have different jobs at the same word. This is the first branching of the tree. At each reversal the set being tested for insertion is temporarily excluded as an insertion source on its own coordinate. Its value can still be obtained and multiplied.

## The same calculation with two reversals

Keep the morphism, but now seek $(1,\{1,g\})$ at level **three**. Use the same letter $x=(g,\{g\})$ and unit $e=x^4$ as before. The following is one successful branch. The algorithm tries all candidate tuples.

1. To justify the outer insertion from $e$ with middle $g$, forbid insertion from $\{1\}$ on that edge. Call the resulting problem $X^-$. We need a value $(g,K)$ with $e\in K$ in the level-two problem $Y$ whose sets contain values of $X^-$. Its letter is $y=(g,\{x\})$ and its unit is $f=y^4=(1,\{e\})$.
2. To build the desired $K$, try a level-two insertion from $f$ with middle $x^3$. Here $x^3\ne e$. Forbid insertion from $\{e\}$ on this edge, obtaining $Y^-$. We now need a tuple $(x^3,J)$ with $f\in J$ in the problem obtained by adding a level-one edge to the root of $X^-$ with child $Y^-$. The original exclusion in $X^-$ still applies. The letter is $(x,\{y\})$ and the unit is $(e,\{f\})$.
3. At level one, insert $y$ from that unit on the new edge. Its two finite tests succeed. The unit remains available with insertion from $\{f\}$ forbidden on this edge, and $y$ is the letter of $Y^-$. Multiply the result by three letters on the left:
   $$
     (x,\{y\})^3(e,\{f,y\})=(x^3,\{y^3,f\}).
   $$
   Thus $f$ belongs to the required set.
4. The second comparison succeeds. The level-two insertion now gives $(1,\{e,x^3\})$. Multiplying by $y$ on the left gives $(g,\{x,e\})$. This answers the first comparison, so the level-three insertion gives $(1,\{1,g\})$.

In the proof, the level-one calculation uses $a^3$ below $a^4$. The level-two insertion puts $(1,\{e,x^3\})$ at $a^\omega$. To see the upper word for $e$ after multiplication, replace one $a^4$ by $a^3$ inside $(a^4)^{n!}$. The resulting finite representative has length $4n!-1$. Left multiplication by $a$ restores length $4n!$. Thus the lower word tends to $a^{\omega+1}$ and the upper word tends to $a^\omega$. The level-two inequality holds for the limits. Distinct finite words at this level are incomparable. The calculation uses agreement in every finite monoid, beyond the particular equality $\mu(a^4)=1$. The level-three insertion is at $(a^\omega)^\omega=a^\omega$. These witnesses explain the outputs of the finite tests. The algorithm constructed no word of infinite length.
