# Reproducing the finite checks and building the paper

The programs work offline. Extract the full source archive and run the commands from the directory containing [VERSION.json](VERSION.json). Use a writable temporary directory. The reference run used CPython 3.12.7. Python 3.10 or later is required. The Python programs use only the standard library.

## Check the distribution

```sh
python -I -B -X utf8 check_files.py --strict
```

This checks every file listed in [SHA256SUMS](SHA256SUMS) and the hashes in the version record. The manifest excludes itself. Strict mode rejects extra files outside Git metadata. Run it before adding any local build products. For a distribution archive, also compare its SHA-256 with the separately supplied digest before extraction. A local manifest alone cannot establish provenance.

## Replay the finite calculations

```sh
python -I -B -X utf8 verify.py
```

[The entry point](verify.py) runs [five programs](checks/run.py) and compares 42 lines against the supplied UTF-8 reference files after normalizing line endings. Expect five PASS lines and a final success message. Inputs, finite ranges and any seeds are in the programs. Leave assertions enabled. For a single test, run e.g. `python -B -X utf8 checks/blocks.py`. The block test imports the adjacent `crt.py`. Use the reference Python version if a different interpreter changes a seeded example.

| Program and reference output | What is checked | Limit of the check |
| --- | --- | --- |
| [reduction.py](checks/reduction.py) · [13 lines](checks/expected/reduction.txt) | For orders 2–5, a three-cell source, binned supplies, padding by 128 copies and pure-cell counts. For each even grid size 2–16, all two-colourings of reflected pairs, their moments and common loss. | Tests finite quota bookkeeping and a colouring model. It does not prove the packing theorem, smoothing or marked convergence. |
| [extrema.py](checks/extrema.py) · [6 lines](checks/expected/extrema.txt) | Four-class differences and a change of coupling, extremal interval allocations on a grid, sign-kernel hit probabilities for orders 2–7 and rational rounding identities. | Local energy inequalities and selected models only. These computations neither evaluate the second cost nor prove simultaneous sharpness or rigidity. |
| [crt.py](checks/crt.py) · [6 lines](checks/expected/crt.txt) | Two prescribed families at orders 2 and 3. The Chinese remainder calculation tests 54 and 66 target probes respectively, including shared targets, extreme residues and carries. | Only blocks with edges in these two examples. No assertion of exhaustive coverage. |
| [blocks.py](checks/blocks.py) · [9 lines](checks/expected/blocks.txt) | Four original blocks at order 2, one completely empty. Inverts selected addresses in empty slots and checks 28 rows at 19 targets, the truncated last slot, and exclusions at the start of a block. | Checks the inverse map and exact integer sums at selected inputs. It gives no uniform error bound. |
| [retention.py](checks/retention.py) · [8 lines](checks/expected/retention.txt) | All 511 nonempty subsets of the integers from 0 through 8 for pairs, and triple examples at primes 5, 7, 11, 17 and 23. Expands Bernoulli hit polynomials and compares local incidence patterns. | Checks finite endpoint identities. It does not construct the limiting comparison sequence or prove identification. |

The tests are illustrations and checks on the arguments. The proofs in the [paper](paper/complete-additive-representations.pdf) stand independently.

## Build the manuscript

Install pdfLaTeX and BibTeX with AMS classes and styles (including `amsart` and `amsplain`), AMS fonts, Latin Modern, T1 support and hyperref. The reference build used TeX Live 2024, pdfTeX 1.40.26 and BibTeX 0.99d. With those commands on PATH, run

```sh
python -I -B -X utf8 paper/build.py --check
```

[The script](paper/build.py) copies the TeX sources, local style and bibliography into a temporary directory. It runs pdfLaTeX once, BibTeX on `main` and pdfLaTeX three more times, with shell escape disabled. The build uses `SOURCE_DATE_EPOCH=1797120000`, `FORCE_SOURCE_DATE=1` and UTC. It reports diagnostics and compares the resulting bytes with the supplied PDF. Different TeX formats, package versions or fonts may change the bytes or page breaks. To keep a separate build for comparison, choose a new output filename, for example

```sh
python -I -B -X utf8 paper/build.py --output ../rebuilt.pdf
```

This leaves the distributed PDF untouched. Typesetting requires neither computational output nor internet access.

The build retains the fixed timestamp of the first edition for reproducibility. The revision date appears on the first page.
