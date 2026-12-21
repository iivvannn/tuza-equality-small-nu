# Equality in Tuza's conjecture for graphs with at most four edge-disjoint triangles

Erdős Problem #167 (Tuza's conjecture): is τ(G) ≤ 2ν(G)?

**Result (computer-assisted).** If ν(G) = k ≤ 4, then τ(G) = 2k if and only if G contains pairwise
edge-disjoint copies of K4 and K5 with #K4 + 2·#K5 = k. In particular no K4-free graph with
1 ≤ ν ≤ 4 attains τ = 2ν.

What is ours and what is not: the bound τ ≤ 2ν for ν ≤ 4 is due to Parker (ν ≤ 3, EJC 2025) and
Masse (ν = 4, 2026); our search re-derives it. The characterisation of the equality case is ours.
Unrefereed Zenodo notes by N. Ma (Dec 2026) claim the bound for ν ≤ 6 and sharper K4-free bounds,
without characterising equality.

- Paper source: `tuza_equality_small_nu.tex`
- Code and reproduction steps: `code/README.md`
- Independent check: on 9 vertices our exhaustive search finds 583 connected graphs with τ = 2ν,
  matching the count in the Erdős Problem a Day report on #167.

AI disclosure: problem search, literature review, reduction, code and draft were produced with
Claude (Anthropic) under the direction of Iván Fuentes.
