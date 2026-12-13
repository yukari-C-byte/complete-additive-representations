# Results and scope

**Complete Additive Representations in Sparse Integer Sets · Discovery Lab · v1.0.0**

Page numbers refer to the [December 13, 2026 manuscript](paper/complete-additive-representations.pdf). The statements there give the full hypotheses.

## The two main results

**Theorem 2.1 (p. 3).** Fix $h\ge 2$. Normalize the source on $A\subseteq\{0,\ldots,n\}$ by $n^{-1/h}$ and give each address $s/n$, $0\le s\le hn$, mass $1/n$, including empty tables. The address marginal must be Lebesgue measure on $[0,h]$, and every row must sum to its address almost surely. The remaining condition is domination of the aggregate row measure by the projection of $\mu^{\otimes h}/h!$ to unordered rows. These conditions suffice along the full sequence.

One may prescribe compatible exact cardinalities. A separate option imposes fixed lower demands at every address of finitely many moving integer intervals, for all rows or for rows with distinct entries. The demands are capped by the corresponding capacities and must hold almost everywhere in the limiting intervals. This option controls size asymptotically. The theorem does not in general permit both options together.

**Theorem 8.1 (p. 22).** Write $k=|A|$ and suppose $|hA|/\binom{k}{h}\to\theta\in(0,1]$. For a prescribed source $\mu$ of positive mass and compatible sizes, uniform binomial selection is attainable exactly when $\theta\mu^{*h}/h!\le dt$. For all $C\subseteq A$ and $1\le j\le h$, the proportion of $hA$ in $jC+(h-j)A$ then differs by $o(1)$ from the probability of at least $j$ successes in $h$ independent trials of success probability $|C|/k$. For a given sequence, equality asymptotically for the maxima at $j=1,h$, each at one interior proportion, forces the whole law. The two proportions can differ. The error is additive on the scale of $|hA|$.

## Other results and proof dependencies

| Location | What the paper establishes |
| --- | --- |
| Proposition 3.1, pp. 4–5 | For two four-cluster laws with matching multiplicity statistics the first cost equals $9/22$ and the second is at least $10/22$. Even finiteness of the second cost remains open. |
| Theorem 3.2, p. 6 | For pairs with an atomless source and prescribed limiting multiplicities, one sequence attains the upper bounds for all closed intervals simultaneously. Another attains the lower bounds. |
| Proposition 4.1 and Lemma 4.2, pp. 7–9 | Finite pattern quotas and short interval covers. Saturating the product budget forces both complete tables and the source distribution. |
| Lemmas 5.1 and 5.2 and Section 6, pp. 10–16 | Induced matchings, grid placement and integer lifts to common targets prove the finite packing statement. |
| Theorems 7.1 and 7.2, p. 17 | Marked tables and joint laws on vertices sampled without replacement. The joint theorem uses positive source mass and the consistency, symmetry, independence and rooted identities specified there. |
| Section 7.4, pp. 21–22 | For pairs the family of limiting expected surviving sum measures over continuous retention functions determines the unmarked unordered law. For triples the joint observations can miss shared integer endpoints. |
| Lemma 8.2 and Proposition 8.3, pp. 23–25 | Fixed-kernel realization and the fixed-source optimum. The examples on p. 25 show why either test alone can fail. |

The discussion of ordinary bases on p. 4 gives a variational characterization. It makes no claim to an exact numerical evaluation of the asymptotic constant in Erdős Problem 791.

**Verification status.** The mathematical proofs have undergone multiple rounds of internal AI-assisted review. Finite computational checks have been performed and reproduced within the project, but the proofs do not depend on these checks. The results have not yet been formally verified in Lean. Given the scope and technical complexity of the proofs, a complete formalization would require substantial additional work. We leave this as a possible direction for future work. The manuscript has not yet undergone human peer review.

[Finite checks and their limits](REPRODUCE.md) · [Contributions and related work](CREDITS.md)
