# Complete Additive Representations in Sparse Integer Sets

**Discovery Lab** · Research manuscript · [v1.0.1](https://github.com/yukari-C-byte/complete-additive-representations/releases/tag/v1.0.1) · 16 December 2026

[Download PDF](https://github.com/yukari-C-byte/complete-additive-representations/releases/download/v1.0.1/complete-additive-representations.pdf) · [Complete source ZIP](https://github.com/yukari-C-byte/complete-additive-representations/releases/download/v1.0.1/complete-additive-representations-v1.0.1.zip) · [Checksums](https://github.com/yukari-C-byte/complete-additive-representations/releases/download/v1.0.1/SHA256SUMS-release.txt)

[Read the paper](paper/complete-additive-representations.pdf) · [LaTeX source](paper/main.tex) · [Results and scope](STATUS.md) · [Reproduce the examples](REPRODUCE.md) · [Cite this work](CITATION.md)

Which sums survive when we keep only half the elements of an integer set? For some sets $A \subseteq \{0,\ldots,n\}$ of size asymptotic to $2\sqrt n$ with $|A+A|\sim n$, the following holds for every half-set $C$. Asymptotically, three quarters of the original sumset survive in $A+C$ and one quarter in $C+C$. The errors tend to zero uniformly over the choices of $C$.

Two results explain the example.

- **Complete tables (Theorem 2.1).** At each possible sum we record all unordered representations by $h$ summands, allowing repetitions. For each fixed $h\ge 2$, we characterize the joint weak limits of the source and the tables and realize them at every sufficiently large integer scale.
- **Selection (Theorem 8.1).** We characterize when a prescribed source and sumset ratio allow every subset to attain the binomial bounds asymptotically, uniformly over all subset sizes. Asymptotic equality in two extremal tests forces this law.

The paper also treats marked and jointly sampled representations, interval restrictions, second moments and independent retention of individual elements. See [attribution and related work](CREDITS.md) and the [bibliography](paper/references.bib).

## Quick checks

From the repository root, with Python 3.10 or later and the standard library, run

```sh
python -I -B -X utf8 check_files.py --strict
python -I -B -X utf8 verify.py
```

The [reproduction guide](REPRODUCE.md) explains how to build the paper, describes each test and links to the expected outputs. See the [version record](VERSION.json), [file manifest](SHA256SUMS) and [release notes](RELEASE.md).

**Verification status.** Internal AI-assisted reviews examined the proofs and reproduced the finite computations. The proofs do not depend on these computations. The results have not been formally verified in Lean. The manuscript has not undergone formal human peer review.

The manuscript, documentation and data are licensed under CC BY 4.0. Code and configuration are licensed under Apache-2.0. See [license terms and font notices](LICENSE.md).
