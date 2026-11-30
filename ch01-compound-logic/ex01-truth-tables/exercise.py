"""Exercise 1.1: Truth Tables & Logical Equivalence (Epp 3rd Ed., Sec 1.1–1.2)."""

from collections.abc import Callable


def implies(p: bool, q: bool) -> bool:
    """Return the truth value of the material conditional (p -> q).

    False only when p is True and q is False; True in all other cases
    (including vacuous truth when p is False).
    """
    raise NotImplementedError


def iff(p: bool, q: bool) -> bool:
    """Return the truth value of the biconditional (p <-> q).

    True if and only if p and q have the same truth value.
    """
    raise NotImplementedError


def truth_assignments(num_vars: int) -> list[tuple[bool, ...]]:
    """Generate all 2^num_vars truth assignments in Epp's standard order.

    Order starts with all True and ends with all False (lexicographically
    descending with True > False).

    Args:
        num_vars: Number of propositional variables (must be >= 0).

    Returns:
        A list of 2^num_vars tuples, each of length num_vars.
        When num_vars == 0, returns [()] (2^0 = 1 empty assignment).

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError


def truth_table(
    formula: Callable[..., bool],
    num_vars: int,
) -> list[tuple[tuple[bool, ...], bool]]:
    """Evaluate a boolean statement form across all 2^num_vars truth assignments.

    Args:
        formula: A callable accepting `num_vars` boolean arguments and
            returning a bool.
        num_vars: Number of propositional variables (must be >= 0).

    Returns:
        A list of (assignment, result) pairs in the same order as
        `truth_assignments(num_vars)`.

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError


def are_equivalent(
    formula_a: Callable[..., bool],
    formula_b: Callable[..., bool],
    num_vars: int,
) -> bool:
    """Return True iff formula_a and formula_b are logically equivalent (A ≡ B).

    Two statement forms are logically equivalent when they produce identical
    truth values on every one of the 2^num_vars truth assignments.

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError


def is_tautology(formula: Callable[..., bool], num_vars: int) -> bool:
    """Return True iff `formula` evaluates to True on every truth assignment.

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError


def is_contradiction(formula: Callable[..., bool], num_vars: int) -> bool:
    """Return True iff `formula` evaluates to False on every truth assignment.

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError


def is_contingency(formula: Callable[..., bool], num_vars: int) -> bool:
    """Return True iff `formula` is neither a tautology nor a contradiction.

    A contingency has at least one True row and at least one False row in its
    truth table.

    Raises:
        ValueError: If num_vars < 0.
    """
    raise NotImplementedError
