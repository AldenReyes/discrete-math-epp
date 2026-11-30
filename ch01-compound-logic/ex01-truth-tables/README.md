# Exercise 1.1: Truth Tables & Logical Equivalence

**Epp 3rd Edition Reference:**
- **Section 1.1:** Logical Form and Logical Equivalence (statement forms, truth tables, logical equivalence, De Morgan's Laws, tautologies, and contradictions)
- **Section 1.2:** Conditional Statements (material conditional $p \to q$, biconditional $p \leftrightarrow q$, contrapositive, converse, and inverse)

## Plain-English Objective

Build a small propositional-logic toolkit in Python that generates every possible truth assignment for $n$ boolean variables, evaluates arbitrary boolean statement forms into truth tables, tests whether two statement forms are logically equivalent (such as De Morgan's Laws), and classifies statement forms as tautologies, contradictions, or contingencies.

## Mathematical Definitions

Let $p, q, r, \dots$ be statement variables taking values in $\{\text{T}, \text{F}\}$ (represented in Python as `True` and `False`).

1. **Material Conditional ($p \to q$):**
   False **only** when $p$ is True and $q$ is False; otherwise True (including **vacuously true** whenever the hypothesis $p$ is False).

   | $p$ | $q$ | $p \to q$ |
   | :-: | :-: | :-------: |
   | T   | T   | T         |
   | T   | F   | F         |
   | F   | T   | T         |
   | F   | F   | T         |

2. **Biconditional ($p \leftrightarrow q$):**
   True if and only if $p$ and $q$ have the same truth value.

3. **Truth Table ($2^n$ Rows):**
   For a statement form in $n \ge 0$ variables, there are $2^n$ distinct truth assignments. Following Epp's textbook convention, list assignments in **descending** boolean order (`True` before `False`), starting with all `True` and ending with all `False`.
   - Special case ($n = 0$): There are $2^0 = 1$ rows, with the empty assignment `()`.

4. **Logical Equivalence ($P \equiv Q$):**
   Two statement forms $P$ and $Q$ over the same $n$ variables are logically equivalent iff they have identical truth values for every one of the $2^n$ truth assignments.
   - **De Morgan's Laws:**
     - $\sim(p \land q) \equiv (\sim p) \lor (\sim q)$
     - $\sim(p \lor q) \equiv (\sim p) \land (\sim q)$

5. **Tautology ($\mathbf{t}$), Contradiction ($\mathbf{c}$), and Contingency:**
   - **Tautology:** Always True on every row of its truth table (e.g., $p \lor \sim p$).
   - **Contradiction:** Always False on every row of its truth table (e.g., $p \land \sim p$).
   - **Contingency:** Neither a tautology nor a contradiction (at least one True row and at least one False row).

## Functions to Implement

Implement the following functions in [`exercise.py`](./exercise.py):

- `implies(p: bool, q: bool) -> bool`
- `iff(p: bool, q: bool) -> bool`
- `truth_assignments(num_vars: int) -> list[tuple[bool, ...]]`
- `truth_table(formula: Callable[..., bool], num_vars: int) -> list[tuple[tuple[bool, ...], bool]]`
- `are_equivalent(formula_a: Callable[..., bool], formula_b: Callable[..., bool], num_vars: int) -> bool`
- `is_tautology(formula: Callable[..., bool], num_vars: int) -> bool`
- `is_contradiction(formula: Callable[..., bool], num_vars: int) -> bool`
- `is_contingency(formula: Callable[..., bool], num_vars: int) -> bool`

## Example Inputs & Outputs

```python
>>> implies(False, False)
True

>>> iff(True, False)
False

>>> truth_assignments(2)
[(True, True), (True, False), (False, True), (False, False)]

>>> truth_assignments(0)
[()]

>>> truth_table(lambda p, q: p and q, 2)
[
    ((True, True), True),
    ((True, False), False),
    ((False, True), False),
    ((False, False), False),
]

>>> # Verify De Morgan's Law: ~(p and q) ≡ (~p) or (~q)
>>> are_equivalent(
...     lambda p, q: not (p and q),
...     lambda p, q: (not p) or (not q),
...     num_vars=2,
... )
True

>>> is_tautology(lambda p: p or (not p), num_vars=1)
True

>>> is_contradiction(lambda p: p and (not p), num_vars=1)
True

>>> is_contingency(lambda p, q: p and q, num_vars=2)
True
```

## Running Tests

```powershell
pytest ch01-compound-logic/ex01-truth-tables
```
