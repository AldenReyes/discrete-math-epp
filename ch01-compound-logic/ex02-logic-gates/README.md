# Exercise 1.2: Software Logic Gates, Half-Adder & Full-Adder

**Epp 3rd Edition Reference:**
- **Section 1.4:** Application: Digital Logic Circuits (NOT, AND, and OR gates, combinational circuits, input/output tables, and circuit equivalence)
- **Section 1.5:** Application: Number Systems and Circuits for Addition (binary addition, XOR, half-adder, and full-adder)

## Plain-English Objective

Model fundamental digital logic gates (`NOT`, `AND`, `OR`, `XOR`) in software using integer bits (`0` and `1`), then compose those gates into a **1-bit half-adder** and a **1-bit full-adder** — the core building blocks of binary arithmetic circuits in a CPU.

## Mathematical Definitions

Signals in a digital logic circuit take binary values in $\{0, 1\}$, corresponding to logical False ($0$) and True ($1$).

1. **Primitive Gates (Epp Sec 1.4):**
   - **NOT (Inverter):** $\text{NOT}(a) = 1$ iff $a = 0$.
   - **AND:** $\text{AND}(a, b) = 1$ iff $a = 1$ and $b = 1$.
   - **OR:** $\text{OR}(a, b) = 1$ iff $a = 1$ or $b = 1$ (inclusive).
   - **XOR (Exclusive-OR):** $\text{XOR}(a, b) = 1$ iff **exactly one** of $a, b$ is $1$. Equivalently, built from primitive gates:
     $$\text{XOR}(a, b) = \text{AND}\bigl(\text{OR}(a, b),\ \text{NOT}(\text{AND}(a, b))\bigr)$$

2. **1-Bit Half-Adder (Epp Sec 1.5):**
   Adds two single bits $a, b \in \{0, 1\}$ and produces a 2-bit sum represented as `(sum_bit, carry_out)` such that:
   $$a + b = \text{sum\_bit} + 2 \cdot \text{carry\_out}$$

   | $a$ | $b$ | `sum_bit` ($S$) | `carry_out` ($C$) |
   | :-: | :-: | :-------------: | :---------------: |
   | 0   | 0   | 0               | 0                 |
   | 0   | 1   | 1               | 0                 |
   | 1   | 0   | 1               | 0                 |
   | 1   | 1   | 0               | 1                 |

   - $S = a \oplus b = \text{XOR}(a, b)$
   - $C = a \land b = \text{AND}(a, b)$

3. **1-Bit Full-Adder (Epp Sec 1.5):**
   Adds two single bits $a, b$ plus an incoming carry bit $c_{\text{in}} \in \{0, 1\}$, returning `(sum_bit, carry_out)` such that:
   $$a + b + c_{\text{in}} = \text{sum\_bit} + 2 \cdot \text{carry\_out}$$
   A full-adder can be built by chaining two half-adders and one `OR` gate.

## Conventions & Edge Cases

- Every function accepts integer bit values `0` or `1` (`Bit = Literal[0, 1]`).
- Passing any value outside `{0, 1}` (for example `-1` or `2`) must raise `ValueError`.
- All outputs must be plain `int` values (`0` or `1`), **not** `bool` (`True` or `False`).
- `half_adder` and `full_adder` return `(sum_bit, carry_out)` in that exact order.

## Functions to Implement

Implement the following functions in [`exercise.py`](./exercise.py):

- `gate_not(a: Bit) -> Bit`
- `gate_and(a: Bit, b: Bit) -> Bit`
- `gate_or(a: Bit, b: Bit) -> Bit`
- `gate_xor(a: Bit, b: Bit) -> Bit`
- `half_adder(a: Bit, b: Bit) -> tuple[Bit, Bit]`
- `full_adder(a: Bit, b: Bit, carry_in: Bit) -> tuple[Bit, Bit]`

*(Challenge: implement `gate_xor`, `half_adder`, and `full_adder` purely by composing your lower-level gates rather than using arithmetic `+` or bitwise `^`.)*

## Example Inputs & Outputs

```python
>>> gate_not(0)
1

>>> gate_and(1, 0)
0

>>> gate_or(1, 0)
1

>>> gate_xor(1, 1)
0

>>> half_adder(1, 1)
(0, 1)  # 1 + 1 = 2 -> sum_bit=0, carry_out=1

>>> full_adder(1, 1, 1)
(1, 1)  # 1 + 1 + 1 = 3 -> sum_bit=1, carry_out=1
```

## Running Tests

```powershell
pytest ch01-compound-logic/ex02-logic-gates
```
