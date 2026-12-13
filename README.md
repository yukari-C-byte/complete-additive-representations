# Complete Additive Representations in Sparse Integer Sets

**Discovery Lab · Research manuscript · v1.0.0 · December 13, 2026**

[Read the paper](paper/complete-additive-representations.pdf) · [LaTeX source](paper/main.tex) · [Results and scope](STATUS.md) · [Reproduce the examples](REPRODUCE.md) · [Cite this work](CITATION.md)

Which sums survive when we keep only half the elements of an integer set? For some sets $A \subseteq \{0,\ldots,n\}$ of size asymptotic to $2\sqrt n$ with $|A+A|\sim n$, every half-set $C$ retains asymptotically three quarters of the sums in $A+C$ and one quarter in $C+C$. The errors tend to zero uniformly over the choices of $C$.

Two results explain the example.

- **Complete tables (Theorem 2.1).** At each possible sum we record all unordered representations by $h$ summands, allowing repetitions. For each fixed $h\ge 2$, we characterize the joint weak limits of the source and the tables and realize them at every sufficiently large integer scale.
- **Selection (Theorem 8.1).** We characterize when a prescribed source and sumset ratio allow every subset to attain the binomial bounds asymptotically, uniformly over its size. Equality in two extremal tests forces this law.

The paper also treats marked and jointly sampled representations, interval restrictions, second moments and independent retention of individual elements. See [attribution and related work](CREDITS.md) and the [bibliography](paper/references.bib).

## Quick checks

From the repository root, with Python 3.10 or later and the standard library, run

```sh
python -I -B -X utf8 check_files.py --strict
python -I -B -X utf8 verify.py
```

The [reproduction guide](REPRODUCE.md) gives build instructions for the 26-page paper, describes each test and links to the expected outputs. See the [version record](VERSION.json), [file manifest](SHA256SUMS) and [release notes](RELEASE.md).

**Verification status.** The mathematical proofs have undergone multiple rounds of internal AI-assisted review. Finite computational checks have been performed and reproduced within the project, but the proofs do not depend on these checks. The results have not yet been formally verified in Lean. Given the scope and technical complexity of the proofs, a complete formalization would require substantial additional work. We leave this as a possible direction for future work. The manuscript has not yet undergone human peer review.

Discovery Lab is an independent project for AI-driven research under human supervision. It is unaffiliated with OpenAI. This work is not an official OpenAI publication.

The manuscript, documentation and data are licensed under CC BY 4.0. Code and configuration are licensed under Apache-2.0. See [license terms and font notices](LICENSE.md).
