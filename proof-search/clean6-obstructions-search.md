# Which comparisons can be separated in clean-6?

The two quantifiers at a fixed word present no mathematical difficulty. If
$U(u)$ has greatest member $D^T_k(u)$, the pointwise product
$R(u)\times U(u)$ satisfies (collect). It is closed and inherits the cut
and product laws from its factors. The difficulty is computing which pairs
occur. In general
$\bigcup_u R(u)\times U(u)\ne(\bigcup_u R(u))\times(\bigcup_u U(u))$.
Already at the first reversal from level two take the morphism recording
the presence of $a$. A lower word containing $a$ cannot have an upper
word omitting it at level one. Both values occur separately.

The following tests a stronger shortcut in the actual instructions.
It adapts [the two counts example](round-boundary.md) to a single input
morphism and uses delimiters so the error survives the two flanks of an
insertion, alternative witnesses and arbitrary products.

## A missing entry in an actual recursive computation

Start the computation of $\mathcal T$ at level four. In its second
ordinary round the prefix is $R=Q_1^4$, one ordinary level-four round
from $u\mapsto(\mu u,\{\mu u\})$. Reversal calls for a level-three
relation with first coordinate $\mu$ and upper values in $R$.
Its starting morphism is
$$
 T_0(u)=(\mu u,\{(\mu u,\{\mu u\})\}).
$$
Write $T_p$ for this morphism followed by $p$ level-three rounds with
middle relation $R$. In computing $T_{p+1}$ the reversed comparison asks
for $m\in R(x)$ and $t\in T_p(h)$ with $x\le_{\Sigma_2} h$.
The actual instructions first build the full sets above words for $T_p$,
keeping the starting morphism of $R$, then copy the one old round of $R$,
then complete the new coordinate by level-two rounds.

**Shortcut tested.** Omit this last block after copying the single old
round. Even if the initial level-two construction is exact, at $p=0$
this loses an actual singleton comparison with idempotent trigger.
Moreover the resulting occurrence table for $T_1$ misses a value even
after closing under products and taking subsets of the set coordinate.
Repeating the omission at every $p$ and restricting triggers to the
previous computed table leaves this value missing at every stage of
this level-three call.

### The single morphism

Use $A=\{a,b,c\}$. A block is the interval strictly between two
consecutive $c$'s. A gap is the interval between two $b$'s with only
$a$'s between them, possibly none. Let $\mu$ be the joint transition
morphism onto its image for three regular languages.

* $P$ asks for some block with an odd number of $b$'s and all gaps
  inside it of even length.
* $O$ asks for every gap to have odd length.
* $E$ asks for every block to have an even number of $b$'s.

These are finite-state conditions. One can track parity since the most
recent $b$, restarting at each $c$, together with parity of the number
of $b$'s since the most recent $c$ and the required success or failure
flags. We use the same letters for the accepting subsets of the image
monoid and suppress hats on morphisms.

Put
$$
 v=a^\omega b,\qquad w=a^{\omega+1}b,\qquad
 x=(c v^{\omega+1}c)^\omega,\qquad h=(c w^\omega c)^\omega.
$$
Powers $y^\omega,y^{\omega+1}$ agree on every pure-order level.
For a direct proof, start with equality of tests at the trivial base.
If the two powers agree on the underlying lattice, polynomial insertion
at $y^\omega$ gives the forward comparison. Applying insertion with
the middle $y^{\omega-1}$ gives the reverse after multiplication by
$y$ on the right, provided that this middle agrees too. Simultaneously
prove agreement for every fixed integer shift by the same argument,
using the opposite shift for the reverse direction. The power identities
hold in each finite monoid by eventual periodicity. Complements preserve
agreement. Thus $x\le_{\Sigma_2}h$ and $a^\omega\le_{\Pi_3}a^{\omega+1}$.

In $R$ the insertion at $a^\omega$ gives a set containing
$\mu(a^{\omega+1})$. Taking products and limits yields
$m=(\mu x,F)\in R(x)$ with
$\mu((c w^{\omega+1}c)^\omega)\in F$.
Let $s=\mu h$, $q=(s,\{s\})$. The trigger $t=(s,\{q\})$ at $h$
is idempotent, so the correct level-three first round supplies
$$
             (s,\{q,qmq\}).
$$
Here $s\in E$. The first coordinate of $qmq$ belongs to $P$, and
its second coordinate meets $O$. Indeed $hxh$ retains the odd block
with even gaps, and the indicated element of $F$ between two copies
of $h$ has every gap odd. All the count assertions follow already on
the finite approximants with sufficiently large factorial exponents.
The consecutive delimiter pairs between copies only add empty blocks.

### Exclusion under the shortcut

In any occurrence $(s',K)$ computed by the shortcut, for each
$(r,G)\in K$ and $g\in G$ there exists a finite list of triples
$(u_i,v_i,w_i)$ of profinite words with
$$
 \mu(\prod_i u_i)=r,\qquad \mu(\prod_i v_i)=g,\qquad
 \mu(\prod_i w_i)=s',\qquad
 u_i\le_{\Sigma_2}w_i,\qquad v_i\in\widehat{A^*}u_i\widehat{A^*}.
 \tag{1}
$$
The empty list is allowed. Initially use a diagonal triple. Products
concatenate lists and passage to limits adds no new finite value.

For an omitted-block comparison with $m'=(r',G')$ and
$t'=(s',K')$, each $g'\in G'$ has such a list for $r',g',s'$.
Indeed take the generators of the copied old round. At an old
generator of word $u$ the old coordinate is still
$(\mu u,\{\mu u\})$. At an inserted generator $u=d^\omega$ the
old singleton trigger has idempotent image $\mu d=\mu u$, so the
chosen old image comes from $u$ or $u z u$ for its middle $z$.
In both cases the new set is bounded by $D_2^{T_p}(u)$, including
after taking powers in the copy. Thus a selected upper value has
a witness $w$ above $u$ with the prescribed first image. Splitting
the selected values in a product and retaining one finite product
with the same finite value at a limit proves the claim. This argument
only needs sound upper bounds.

Now $K'^2=K'$ at a trigger. For a member of
$K'\cup K'\{m'\}K'$ choose an exponent $N\ge3$ with
$(s')^N=(s')^\omega$. An old member factors into $N$ members of
$K'$. A new sandwich factors into $N-1$ old members and $m'$,
by splitting one flank. Factor the desired inner image accordingly.
Apply the preceding lists to the middle and the induction hypothesis
to each old member, then concatenate. The resulting last image is
$(s')^\omega$, as required. Old members used in this step must
belong to the previous computed table. This holds automatically for
$p=0$. At later stages one can enforce it by testing the trigger
against that table, as in computing the generators from old values.
If a fresh recursive evaluation of the reversed comparison instead
retains *exact* $T_p$ triggers absent from the shortcut table, this
induction makes no claim beyond $p=0$.

Finally (1) precludes $r\in P$, $g\in O$ and $s'\in E$. Cut
$\prod_i u_i$ around a witnessing block and its two delimiters.
Refine these cuts against the triple boundaries as in the cut lemma
of clean-6. Each piece inside the block contains at most one $b$.
Otherwise it has a gap of even length, also a factor of $v_i$,
contradicting $g\in O$. These factor assertions follow on finite
words and pass to profinite factors by clopen regular tests and
density. Transfer the refined cuts to the $w_i$ by polynomial cut
transfer. Each delimiter remains a single $c$, and each intervening
piece still has no $c$ and exactly its old count of zero or one $b$.
These tests and their complements belong to $\Sigma_2$. Hence
$\prod_i w_i$ has an odd block, contradicting $s'\in E$.

For the singleton comparison itself use $r'=\mu x$, the indicated
member of $F$ and $s'=\mu h$. For the table use $qmq$. The exclusion
survives taking subsets because one specific member is required.

**Scope.** The first failed table is a genuine recursive subproblem
starting from a single ordinary morphism. At later stages the preceding
induction is for the shortcut that also restricts triggers to the
previous shortcut table. This does not prove that the final level-four
$\mathcal T$ changes. It does not rule out alternative algorithms for
the pointwise product, in particular simultaneous saturation with
separate bounds on the coordinates. The trivial group is already a
group base, so the failure persists as a counterexample to a proposed
uniform shortcut for group bases.

## What one morphism can encode

The input and the starting morphisms in this example all derive from
the same $\mu$. The relation $R$ at the lower word still cannot be
replaced pointwise by a finite morphism with a fixed decoding of
its fibres. On unary words with $\mu(a)$ a generator of a group of
order two, $R=Q_1^4$ has only singleton sets at every finite word,
since level four isolates finite words in the upward direction.
At $a^\omega$ it has the full group by insertion of $a^{\omega+1}$.
A finite morphism takes the same value on some $a^{n!}$ as on
$a^\omega$. Thus even this reachable relation is not recognizable.
This is a pointwise obstruction, not a prohibition on using a
different finite quotient for a particular projected query.
