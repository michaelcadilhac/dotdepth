# A complete-block separator for the M1250 joint defects

The 1,250-element block-parser monoid is defined in
`sigma3-lower-profile-stability-obstruction.md`. Its certified first
expansion has 39,145 elements and 9,308 graph pairs. This note gives a
single original-alphabet separator for all 25 primitive defects of
that graph. They coincide with the joint base-imprint exceptions.

Let D={a,b,#}, and let A be D together with the opening bracket, field
separator, and closing bracket. Let K consist of words over D in which
two consecutive occurrences of # enclose an aa-free factor. Thus
K=D* # H # D*, where H consists of aa-free words over {a,b}. The
language H is Π₂, so K is Σ₃. Let P and Q consist of complete blocks
whose first and second fields respectively belong to K. The other
fields may be any words over D. Both P and Q belong to Σ₃.

Consider the union L of these four languages.

1. Words with no opening bracket before a closing bracket.
2. Words in (A∖{opening bracket})* Q A*.
3. Words in A* P (A∖{closing bracket})*.
4. Words in A* P Q A*.

The first condition is Π₁. The remaining conditions are Σ₃ by
concatenation and alphabet tests. The second and third clauses can
apply to words with partial blocks at their ends. This lets one
separator handle both the original boundary-state defect and the
defects in partial-block fibers.

The verifier evaluates the union directly on every reachable product
state of the literal transformation action and a finite automaton for
L. A candidate block starts at each opening bracket and ends at the
next closing bracket if its fields are valid. The automaton remembers
whether that opening bracket was the first, or followed a complete P
block immediately. A Q block in either case accepts permanently.
A closing bracket also records whether it ended a P block, for the
third clause. The opening-bracket/closing-bracket subsequence flag
handles the first clause independently of block validity. This
recognizes the displayed union on arbitrary words.

The verifier uses the saved independent exact base report and binds
its input files by SHA-256. It checks reflexivity and multiplicativity,
enumerates the square-pruned joint supports for every maximal base
rating and idempotent root, then separately enumerates all missing
idempotent sandwich products from the exact base pair relation. The
two sets agree. The verifier checks 16,541 joint supports and 889,253
primitive sandwiches after deduplicating the left products. Its DFA
product reaches 3,210 states. Every exceptional source fiber is
accepted everywhere and every corresponding target fiber is rejected
everywhere.

The independent joint-base and linked-middle audit is in
`sigma3-linked-middle-and-joint-base-audit.md`. The finite checks and
the audited joint criterion prove pair completeness already at the
first graph using factorization forests and polynomial factor transfer.
The M1250 obstruction to stable BΣ₂ refinements remains valid for this
complete graph.

Run the base verifier first if its report is missing, then run:

    python experiments/verify_sigma3_parser1250_separator.py proof-search/_archive/research-cache/lower-profile-parser1250

The result is stored as
`proof-search/_archive/research-cache/lower-profile-parser1250/complete-block-separator-verification.json`.
