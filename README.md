# A sharp Gross–Wigner support threshold for Thio et al.’s question. Extending Prakash and Gupta’s noisy Strange example

**Authors:** Haobo Ma, Wenlin Zhang

The noisy Strange qutrit of Prakash and Gupta (2019, Eq. (21) at ν=0 and the text after Eq. (22)) answers the question of Thio, De Bièvre, Barnes and Arvidsson-Shukur (arXiv:2611.04009v1, p. 6, Appendix A after Eq. (A13)) in the negative within the Gross–Wigner class. At fixed-purity Shannon equality the support size need not be a multiple of the dimension. We prove a sharp threshold by bounding the sum of the omitted phase-point operators. In odd dimension d > 1, every set of at least d² − d points supports a uniform Wigner law, and some sets of size d² − d − 1 do not. For a qutrit, exact enumeration gives the support sizes 3, 5, 6, 7, 8, 9.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25484020](https://doi.org/10.5281/zenodo.25484020)
- Concept DOI: [https://doi.org/10.5281/zenodo.25484019](https://doi.org/10.5281/zenodo.25484019)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [thio-2026-saturation-support-multiples](https://mathesis-omega-research.apps.chrono-ai.fun/papers/thio-2026-saturation-support-multiples?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sharp Gross–Wigner support threshold for Thio et al.’s question. Extending Prakash and Gupta’s noisy Strange example. Mathesis, version 3. https://doi.org/10.5281/zenodo.25484020

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b004f338e0135068e9be077ee3abb86442fc248c/D5/S3/Quantum/Magic/ThioSaturationRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b004f338e0135068e9be077ee3abb86442fc248c/D5/S3/Quantum/Magic/ThioSaturationRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
