# Discrete Math Coding Katas (Epp, 3rd Edition)

A hands-on, test-driven self-study repository translating high-ROI concepts from *Discrete Mathematics with Applications* (3rd Edition) by Susanna S. Epp into Python coding exercises.

See [HANDOFF.md](./HANDOFF.md) for workspace rules and workflow conventions.

## Running Tests

`pytest` is installed in the local `.venv` managed by `uv`. Run the full test suite from the repository root (PowerShell or Git-Bash):

```powershell
uv run pytest
```

Or run a single exercise's tests:

```powershell
uv run pytest ch01-compound-logic/ex01-truth-tables
```

*(If you activate `.venv` first — `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/Scripts/activate` in Git-Bash — you can invoke `pytest` directly.)*

## High-ROI Curriculum Map & Progress Checklist

### Chapter 1 — Logic of Compound Statements (`ch01-compound-logic/`)
- [ ] [`ex01-truth-tables`](./ch01-compound-logic/ex01-truth-tables/README.md) — Truth table generator, logical equivalence checker (De Morgan's Laws), tautologies, contradictions, and contingencies *(Epp Sec 1.1–1.2)*
- [ ] [`ex02-logic-gates`](./ch01-compound-logic/ex02-logic-gates/README.md) — Software logic gates (`NOT`, `AND`, `OR`, `XOR`), 1-bit half-adder, and 1-bit full-adder *(Epp Sec 1.4–1.5)*
- [ ] `ex03-ripple-carry-twos-complement` *(planned)* — 8-bit ripple-carry adder and two's complement representation *(Epp Sec 1.5)*

### Chapter 2 — Logic of Quantified Statements (`ch02-quantifiers/`)
- [ ] `ex01-finite-quantifiers` *(planned)* — Finite-domain `all()` / `any()` evaluators, nested quantifier order-swapping ($\forall x \exists y$ vs. $\exists y \forall x$), and vacuous truth checks *(Epp Sec 2.1–2.3)*

### Chapter 3 — Elementary Number Theory (`ch03-number-theory/`)
- [ ] `ex01-modular-primes` *(planned)* — Quotient–Remainder (`div`/`mod`), Sieve of Eratosthenes, prime factorization, Extended Euclidean algorithm, and modular inverse *(Epp Sec 3.3–3.5, 3.8)*

### Chapter 4 (+ Sec 3.8) — Induction & Loop Invariants (`ch04-induction-invariants/`)
- [ ] `ex01-induction-summations` *(planned)* — Empirical closed-form vs. iterative summation verifiers *(Epp Sec 4.1–4.3)*
- [ ] `ex02-loop-invariants` *(planned)* — Division and Euclidean algorithms instrumented with `assert` loop invariants *(Epp Sec 3.8, 4.5)*

### Chapter 5 — Set Theory (`ch05-set-theory/`)
- [ ] `ex01-diy-set-ops` *(planned)* — DIY set operations (`union`, `intersection`, `difference`, `cartesian_product`, `power_set`) built from plain lists without built-in `set` methods *(Epp Sec 5.1–5.3)*

### Chapter 6 — Counting & Probability (`ch06-counting/`)
- [ ] `ex01-combinatorics` *(planned)* — DIY permutation & combination generators (without `itertools`), $P(n,r)$ / $C(n,r)$, Pascal's identity, and inclusion–exclusion *(Epp Sec 6.2–6.7)*

### Chapter 7 — Functions (`ch07-functions/`)
- [ ] `ex01-finite-functions` *(planned)* — Finite function checkers (`is_injective`, `is_surjective`, `is_bijective`), function composition, and inverse builders *(Epp Sec 7.1–7.4)*

### Chapter 8 — Recursion (`ch08-recursion/`)
- [ ] `ex01-recurrence-benchmarks` *(planned)* — Call-tree depth/trace visualizer and naive recursion vs. memoization vs. closed-form benchmarks for textbook recurrences *(Epp Sec 8.1–8.3)*

### Chapter 9 — Efficiency of Algorithms (`ch09-algorithm-efficiency/`)
- [ ] `ex01-search-op-counting` *(planned)* — Operation-counting (not just wall-clock timing) for Sequential Search vs. Binary Search across scaling input sizes *(Epp Sec 9.1–9.4)*
- [ ] `ex02-sort-op-counting` *(planned)* — Operation-counting for Insertion Sort vs. Merge Sort ($O(n^2)$ vs. $O(n \log n)$) across scaling input sizes *(Epp Sec 9.3–9.5)*

### Chapter 10 — Relations (`ch10-relations/`)
- [ ] `ex01-relation-properties` *(planned)* — Relation property testers (`is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`) on tuple lists/matrices plus equivalence class & partition builders *(Epp Sec 10.1–10.3)*
- [ ] `ex02-topological-sort` *(planned)* — Partial orders and topological sort *(Epp Sec 10.5)*

### Chapter 11 — Graphs & Trees (`ch11-graphs-trees/`)
- [ ] `ex01-graph-traversal` *(planned)* — Adjacency list $\leftrightarrow$ matrix converter, BFS shortest path, and DFS cycle detection *(Epp Sec 11.1–11.3)*
- [ ] `ex02-dijkstra` *(planned)* — Weighted graphs and Dijkstra's shortest-path algorithm *(Epp Sec 11.5)*
- [ ] `ex03-mst` *(planned)* — Minimum Spanning Tree (Kruskal's with Union-Find or Prim's) *(Epp Sec 11.6)*

### Chapter 12 — Regular Expressions & Finite-State Automata (`ch12-automata-regex/`)
- [ ] `ex01-dfa-engine` *(planned)* — Dictionary-driven Deterministic Finite Automaton (DFA) engine for string and state parsing *(Epp Sec 12.1–12.2)*
