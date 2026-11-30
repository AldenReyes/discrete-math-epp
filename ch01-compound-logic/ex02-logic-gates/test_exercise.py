"""Pytest suite for Exercise 1.2: Software Logic Gates, Half-Adder & Full-Adder."""

import importlib.util
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location(
    "ch01_ex02_exercise",
    Path(__file__).with_name("exercise.py"),
)
assert _SPEC is not None and _SPEC.loader is not None
exercise = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(exercise)

gate_not = exercise.gate_not
gate_and = exercise.gate_and
gate_or = exercise.gate_or
gate_xor = exercise.gate_xor
half_adder = exercise.half_adder
full_adder = exercise.full_adder


def _assert_bit_int(value: object, expected: int) -> None:
    """Assert `value` equals `expected` and is an actual int (not bool)."""
    assert type(value) is int
    assert value == expected


# ---------------------------------------------------------------------------
# Primitive logic gates
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(("a", "expected"), [(0, 1), (1, 0)])
def test_gate_not_truth_table(a: int, expected: int) -> None:
    _assert_bit_int(gate_not(a), expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (0, 0, 0),
        (0, 1, 0),
        (1, 0, 0),
        (1, 1, 1),
    ],
)
def test_gate_and_truth_table(a: int, b: int, expected: int) -> None:
    _assert_bit_int(gate_and(a, b), expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (0, 0, 0),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 1),
    ],
)
def test_gate_or_truth_table(a: int, b: int, expected: int) -> None:
    _assert_bit_int(gate_or(a, b), expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (0, 0, 0),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0),
    ],
)
def test_gate_xor_truth_table(a: int, b: int, expected: int) -> None:
    _assert_bit_int(gate_xor(a, b), expected)


# ---------------------------------------------------------------------------
# Gate-level logical identities (De Morgan's & XOR equivalence)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("a", [0, 1])
@pytest.mark.parametrize("b", [0, 1])
def test_gates_satisfy_de_morgan_laws(a: int, b: int) -> None:
    assert gate_not(gate_and(a, b)) == gate_or(gate_not(a), gate_not(b))
    assert gate_not(gate_or(a, b)) == gate_and(gate_not(a), gate_not(b))


@pytest.mark.parametrize("a", [0, 1])
@pytest.mark.parametrize("b", [0, 1])
def test_xor_matches_primitive_gate_definition(a: int, b: int) -> None:
    """XOR(a, b) == AND(OR(a, b), NOT(AND(a, b)))."""
    primitive_xor = gate_and(gate_or(a, b), gate_not(gate_and(a, b)))
    assert gate_xor(a, b) == primitive_xor


# ---------------------------------------------------------------------------
# 1-Bit Half-Adder
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("a", "b", "expected_sum", "expected_carry"),
    [
        (0, 0, 0, 0),
        (0, 1, 1, 0),
        (1, 0, 1, 0),
        (1, 1, 0, 1),
    ],
)
def test_half_adder_truth_table(
    a: int,
    b: int,
    expected_sum: int,
    expected_carry: int,
) -> None:
    sum_bit, carry_out = half_adder(a, b)
    _assert_bit_int(sum_bit, expected_sum)
    _assert_bit_int(carry_out, expected_carry)
    assert a + b == sum_bit + 2 * carry_out


# ---------------------------------------------------------------------------
# 1-Bit Full-Adder
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("a", "b", "carry_in", "expected_sum", "expected_carry"),
    [
        (0, 0, 0, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 1, 0, 1, 0),
        (0, 1, 1, 0, 1),
        (1, 0, 0, 1, 0),
        (1, 0, 1, 0, 1),
        (1, 1, 0, 0, 1),
        (1, 1, 1, 1, 1),
    ],
)
def test_full_adder_truth_table(
    a: int,
    b: int,
    carry_in: int,
    expected_sum: int,
    expected_carry: int,
) -> None:
    sum_bit, carry_out = full_adder(a, b, carry_in)
    _assert_bit_int(sum_bit, expected_sum)
    _assert_bit_int(carry_out, expected_carry)
    assert a + b + carry_in == sum_bit + 2 * carry_out


# ---------------------------------------------------------------------------
# Boundary / Invalid bit validation
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("invalid", [-1, 2])
def test_invalid_bit_raises_value_error(invalid: int) -> None:
    with pytest.raises(ValueError):
        gate_not(invalid)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        gate_and(invalid, 0)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        gate_and(0, invalid)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        gate_or(invalid, 1)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        gate_xor(1, invalid)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        half_adder(invalid, 0)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        full_adder(0, 0, invalid)  # type: ignore[arg-type]
