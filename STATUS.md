# Results and scope

**Complete Additive Representations in Sparse Integer Sets · Discovery Lab**

See the [paper](paper/complete-additive-representations.pdf) for the full hypotheses.

## The two main results

**Theorem 2.1.** Fix $h\ge 2$. Normalize the source on $A\subseteq\{0,\ldots,n\}$ by $n^{-1/h}$ and give each address $s/n$, $0\le s\le hn$, mass $1/n$, including empty tables. The address marginal must be Lebesgue measure on $[0,h]$, and every row must sum to its address almost surely. The remaining condition is domination of the aggregate row measure by the projection of $\mu^{\otimes h}/h!$ to unordered rows. These conditions suffice along the full sequence.

One may prescribe compatible exact cardinalities. A separate option imposes fixed lower demands at every address of finitely many moving integer intervals, for all rows or for rows with distinct entries. The demands are capped by the corresponding capacities and must hold almost everywhere in the limiting intervals. This option controls size asymptotically. The theorem does not in general permit both options together.

**Theorem 8.1.** Write $k=|A|$ and suppose $|hA|/\binom{k}{h}\to\theta\in(0,1]$. For a prescribed source $\mu$ of positive mass and compatible sizes, uniform binomial selection is attainable exactly when $\theta\mu^{*h}/h!\le dt$. In a realization of this law, for all $C\subseteq A$ and $1\le j\le h$, the proportion of $hA$ in $jC+(h-j)A$ differs by $o(1)$ from the probability of at least $j$ successes in $h$ independent trials of success probability $|C|/k$. For a given sequence, asymptotic equality in the two tests that maximize this proportion for $j=1,h$, each at one interior selection proportion, forces the whole law. The two selection proportions can differ. The error is additive on the scale of $|hA|$.

## Other results and proof dependencies

| Location | What the paper establishes |
| --- | --- |
| Proposition 3.1 | Two four-cluster laws have matching multiplicity statistics. The first cost equals $9/22$ and the second is at least $10/22$. Whether the second cost is finite remains open. |
| Theorem 3.2 | For pairs with an atomless source and prescribed limiting multiplicities, one sequence attains the upper bounds for all closed intervals simultaneously. Another attains the lower bounds. |
| Proposition 4.1 and Lemma 4.2 | Finite pattern quotas and short interval covers. Saturating the product budget forces both complete tables and the source distribution. |
| Lemmas 5.1 and 5.2 and Section 6 | Induced matchings, grid placement and integer lifts to common targets prove the finite packing statement. |
| Theorems 7.1 and 7.2 | Marked tables and joint laws on vertices sampled without replacement. The joint theorem uses positive source mass and the consistency, symmetry, independence and rooted identities specified there. |
| Section 7.4 | For pairs the family of limiting expected surviving sum measures over continuous retention functions determines the unmarked unordered law. For triples the joint observations can miss shared integer endpoints. |
| Lemma 8.2 and Proposition 8.3 | Fixed-kernel realization and the fixed-source optimum. The examples at the end of Section 8 show why either test alone can fail. |

The discussion of ordinary bases in Section 2 gives a variational characterization. It makes no claim to an exact numerical evaluation of the asymptotic constant in Erdős Problem 791.

**Verification status.** Internal AI-assisted reviews examined the proofs and reproduced the finite computations. The proofs do not depend on these computations. The results have not been formally verified in Lean. The manuscript has not undergone formal human peer review.

[Finite checks and their limits](REPRODUCE.md) · [Contributions and related work](CREDITS.md)
