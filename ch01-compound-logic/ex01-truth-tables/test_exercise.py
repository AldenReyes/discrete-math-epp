"""Pytest suite for Exercise 1.1: Truth Tables & Logical Equivalence."""

import importlib.util
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "ch01_ex01_exercise",
    Path(__file__).with_name("exercise.py"),
)
assert _SPEC is not None and _SPEC.loader is not None
exercise = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(exercise)

implies = exercise.implies
iff = exercise.iff
truth_assignments = exercise.truth_assignments
truth_table = exercise.truth_table
are_equivalent = exercise.are_equivalent
is_tautology = exercise.is_tautology
is_contradiction = exercise.is_contradiction
is_contingency = exercise.is_contingency


# ---------------------------------------------------------------------------
# Connectives: implies (p -> q) and iff (p <-> q)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("p", "q", "expected"),
    [
        (True, True, True),
        (True, False, False),
        (False, True, True),   # Vacuous truth
        (False, False, True),  # Vacuous truth
    ],
)
def test_implies_truth_table(p: bool, q: bool, expected: bool) -> None:
    result = implies(p, q)
    assert result is expected


@pytest.mark.parametrize(
    ("p", "q", "expected"),
    [
        (True, True, True),
        (True, False, False),
        (False, True, False),
        (False, False, True),
    ],
)
def test_iff_truth_table(p: bool, q: bool, expected: bool) -> None:
    result = iff(p, q)
    assert result is expected


# ---------------------------------------------------------------------------
# Truth assignments (2^n rows in Epp's standard T-before-F order)
# ---------------------------------------------------------------------------


def test_truth_assignments_zero_variables() -> None:
    """Mathematical edge case: 2^0 = 1 empty assignment."""
    assert truth_assignments(0) == [()]


def test_truth_assignments_one_variable() -> None:
    assert truth_assignments(1) == [(True,), (False,)]


def test_truth_assignments_two_variables_epp_order() -> None:
    assert truth_assignments(2) == [
        (True, True),
        (True, False),
        (False, True),
        (False, False),
    ]


def test_truth_assignments_three_variables_count_and_endpoints() -> None:
    rows = truth_assignments(3)
    assert len(rows) == 8
    assert rows[0] == (True, True, True)
    assert rows[-1] == (False, False, False)
    assert len(set(rows)) == 8


def test_truth_assignments_negative_raises_value_error() -> None:
    with pytest.raises(ValueError):
        truth_assignments(-1)


# ---------------------------------------------------------------------------
# Truth table evaluation
# ---------------------------------------------------------------------------


def test_truth_table_conjunction() -> None:
    assert truth_table(lambda p, q: p and q, 2) == [
        ((True, True), True),
        ((True, False), False),
        ((False, True), False),
        ((False, False), False),
    ]


def test_truth_table_disjunction() -> None:
    assert truth_table(lambda p, q: p or q, 2) == [
        ((True, True), True),
        ((True, False), True),
        ((False, True), True),
        ((False, False), False),
    ]


def test_truth_table_zero_variable_constant() -> None:
    assert truth_table(lambda: True, 0) == [((), True)]
    assert truth_table(lambda: False, 0) == [((), False)]


def test_truth_table_three_variables() -> None:
    rows = truth_table(lambda p, q, r: (p and q) or r, 3)
    assert len(rows) == 8
    assert rows[0] == ((True, True, True), True)
    assert rows[1] == ((True, True, False), True)
    assert rows[3] == ((True, False, False), False)
    assert rows[-1] == ((False, False, False), False)


def test_truth_table_negative_vars_raises_value_error() -> None:
    with pytest.raises(ValueError):
        truth_table(lambda: True, -2)


# ---------------------------------------------------------------------------
# Logical equivalence (Epp Sec 1.1 & 1.2)
# ---------------------------------------------------------------------------


def test_de_morgan_law_negated_conjunction() -> None:
    """~(p ∧ q) ≡ (~p) ∨ (~q)."""
    assert are_equivalent(
        lambda p, q: not (p and q),
        lambda p, q: (not p) or (not q),
        num_vars=2,
    ) is True


def test_de_morgan_law_negated_disjunction() -> None:
    """~(p ∨ q) ≡ (~p) ∧ (~q)."""
    assert are_equivalent(
        lambda p, q: not (p or q),
        lambda p, q: (not p) and (not q),
        num_vars=2,
    ) is True


def test_double_negation_equivalence() -> None:
    """~(~p) ≡ p."""
    assert are_equivalent(
        lambda p: not (not p),
        lambda p: p,
        num_vars=1,
    ) is True


def test_distributive_law_three_variables() -> None:
    """p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)."""
    assert are_equivalent(
        lambda p, q, r: p and (q or r),
        lambda p, q, r: (p and q) or (p and r),
        num_vars=3,
    ) is True


def test_conditional_disjunction_equivalence() -> None:
    """(p -> q) ≡ (~p ∨ q)."""
    assert are_equivalent(
        lambda p, q: implies(p, q),
        lambda p, q: (not p) or q,
        num_vars=2,
    ) is True


def test_contrapositive_equivalence() -> None:
    """(p -> q) ≡ (~q -> ~p)."""
    assert are_equivalent(
        lambda p, q: implies(p, q),
        lambda p, q: implies(not q, not p),
        num_vars=2,
    ) is True


def test_converse_is_not_equivalent() -> None:
    """Converse error: (p -> q) is NOT logically equivalent to (q -> p)."""
    assert are_equivalent(
        lambda p, q: implies(p, q),
        lambda p, q: implies(q, p),
        num_vars=2,
    ) is False


def test_inverse_is_not_equivalent() -> None:
    """Inverse error: (p -> q) is NOT logically equivalent to (~p -> ~q)."""
    assert are_equivalent(
        lambda p, q: implies(p, q),
        lambda p, q: implies(not p, not q),
        num_vars=2,
    ) is False


def test_are_equivalent_zero_variables() -> None:
    assert are_equivalent(lambda: True, lambda: True, num_vars=0) is True
    assert are_equivalent(lambda: True, lambda: False, num_vars=0) is False


def test_are_equivalent_negative_vars_raises_value_error() -> None:
    with pytest.raises(ValueError):
        are_equivalent(lambda: True, lambda: True, num_vars=-1)


# ---------------------------------------------------------------------------
# Tautology, Contradiction, and Contingency
# ---------------------------------------------------------------------------


def test_is_tautology() -> None:
    # Law of Excluded Middle: p ∨ ~p
    assert is_tautology(lambda p: p or (not p), num_vars=1) is True
    # Modus Ponens tautology: ((p -> q) ∧ p) -> q
    assert is_tautology(
        lambda p, q: implies(implies(p, q) and p, q),
        num_vars=2,
    ) is True
    # 0-variable constant True
    assert is_tautology(lambda: True, num_vars=0) is True
    # Non-tautologies
    assert is_tautology(lambda p, q: p and q, num_vars=2) is False
    assert is_tautology(lambda p: p and (not p), num_vars=1) is False


def test_is_contradiction() -> None:
    # p ∧ ~p
    assert is_contradiction(lambda p: p and (not p), num_vars=1) is True
    # Negation of Law of Excluded Middle: ~(p ∨ ~p)
    assert is_contradiction(lambda p: not (p or (not p)), num_vars=1) is True
    # 0-variable constant False
    assert is_contradiction(lambda: False, num_vars=0) is True
    # Non-contradictions
    assert is_contradiction(lambda p, q: p or q, num_vars=2) is False
    assert is_contradiction(lambda p: p or (not p), num_vars=1) is False


def test_is_contingency() -> None:
    assert is_contingency(lambda p: p, num_vars=1) is True
    assert is_contingency(lambda p, q: p and q, num_vars=2) is True
    assert is_contingency(lambda p, q: implies(p, q), num_vars=2) is True
    # Tautologies and contradictions are not contingencies
    assert is_contingency(lambda p: p or (not p), num_vars=1) is False
    assert is_contingency(lambda p: p and (not p), num_vars=1) is False
    # A 0-variable formula has only 1 row, so it can never be a contingency
    assert is_contingency(lambda: True, num_vars=0) is False
    assert is_contingency(lambda: False, num_vars=0) is False


@pytest.mark.parametrize("classifier", [is_tautology, is_contradiction, is_contingency])
def test_classifiers_negative_vars_raises_value_error(classifier) -> None:
    with pytest.raises(ValueError):
        classifier(lambda: True, -1)
