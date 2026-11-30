"""Exercise 1.2: Software Logic Gates, Half-Adder & Full-Adder (Epp 3rd Ed., Sec 1.4–1.5)."""

from typing import Literal

Bit = Literal[0, 1]


def gate_not(a: Bit) -> Bit:
    """Return the logical NOT (inversion) of a single bit (0 or 1).

    Args:
        a: Input bit (0 or 1).

    Returns:
        Plain int bit (0 or 1, not bool).

    Raises:
        ValueError: If `a` is not 0 or 1.
    """
    raise NotImplementedError


def gate_and(a: Bit, b: Bit) -> Bit:
    """Return the logical AND of two bits (0 or 1).

    Args:
        a: First input bit (0 or 1).
        b: Second input bit (0 or 1).

    Returns:
        Plain int bit (0 or 1, not bool).

    Raises:
        ValueError: If `a` or `b` is not 0 or 1.
    """
    raise NotImplementedError


def gate_or(a: Bit, b: Bit) -> Bit:
    """Return the logical OR of two bits (0 or 1).

    Args:
        a: First input bit (0 or 1).
        b: Second input bit (0 or 1).

    Returns:
        Plain int bit (0 or 1, not bool).

    Raises:
        ValueError: If `a` or `b` is not 0 or 1.
    """
    raise NotImplementedError


def gate_xor(a: Bit, b: Bit) -> Bit:
    """Return the logical XOR (exclusive-OR) of two bits (0 or 1).

    Challenge: compose this using `gate_not`, `gate_and`, and `gate_or`.

    Args:
        a: First input bit (0 or 1).
        b: Second input bit (0 or 1).

    Returns:
        Plain int bit (0 or 1, not bool).

    Raises:
        ValueError: If `a` or `b` is not 0 or 1.
    """
    raise NotImplementedError


def half_adder(a: Bit, b: Bit) -> tuple[Bit, Bit]:
    """Add two 1-bit inputs and return `(sum_bit, carry_out)`.

    Satisfies: a + b == sum_bit + 2 * carry_out.

    Args:
        a: First input bit (0 or 1).
        b: Second input bit (0 or 1).

    Returns:
        Tuple `(sum_bit, carry_out)` of plain int bits (0 or 1).

    Raises:
        ValueError: If `a` or `b` is not 0 or 1.
    """
    raise NotImplementedError


def full_adder(a: Bit, b: Bit, carry_in: Bit) -> tuple[Bit, Bit]:
    """Add two 1-bit inputs plus an incoming carry bit; return `(sum_bit, carry_out)`.

    Satisfies: a + b + carry_in == sum_bit + 2 * carry_out.
    Challenge: compose this from two `half_adder` calls and a `gate_or`.

    Args:
        a: First input bit (0 or 1).
        b: Second input bit (0 or 1).
        carry_in: Incoming carry bit (0 or 1).

    Returns:
        Tuple `(sum_bit, carry_out)` of plain int bits (0 or 1).

    Raises:
        ValueError: If any input is not 0 or 1.
    """
    raise NotImplementedError
