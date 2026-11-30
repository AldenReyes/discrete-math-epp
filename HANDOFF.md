# Project Handoff: Discrete Math Coding Katas (Epp, 3rd Ed.)

## Project Goal
Build a local self-study repository (`discrete-math-epp/`) that translates high-ROI concepts from *Discrete Mathematics with Applications* (3rd Edition) by Susanna S. Epp into hands-on coding exercises.

## Environment & Tooling
- **OS / Shell:** Windows 11, Git-Bash (use Bash syntax for all terminal commands).
- **Primary Language:** Python 3 (preferred for clean set/logic syntax and `pytest`) — JavaScript (Node.js) is also acceptable if requested for a specific exercise.
- **Test Runner:** `pytest` (Python) or `node --test` (JavaScript).

## Critical Agent Rules (Read First)
1. **Scaffold Only — Never Solve:** When creating an exercise, write the problem description, starter function signatures (raising `NotImplementedError`), and a complete test suite. **Do not implement the solution logic** unless explicitly asked for a worked example or solution review.
2. **Test-Driven Learning:** Every exercise must ship with failing unit tests that verify edge cases (including mathematical edge cases like empty sets, vacuous truth, and boundary values).
3. **Socratic Hints:** If the user asks for help on an exercise, give conceptual hints or point out the mathematical property involved rather than handing over the full code fix.
4. **Math-to-Code Bridge:** Every exercise `README.md` must explicitly state which Epp 3rd Edition section it maps to and explain the mathematical concept being modeled.

## Repository Structure
```text
discrete-math-epp/
├── HANDOFF.md
├── README.md                  # Progress tracker across chapters
├── ch01-compound-logic/
│   ├── ex01-truth-tables/
│   │   ├── README.md          # Concept, Epp section, and prompt
│   │   ├── exercise.py        # Starter stubs (NotImplementedError)
│   │   └── test_exercise.py   # Pytest suite (failing by default)
│   └── ex02-logic-gates/
├── ch02-quantifiers/
├── ch03-number-theory/
├── ch04-induction-invariants/
├── ch05-set-theory/
├── ch06-counting/
├── ch07-functions/
├── ch08-recursion/
├── ch09-algorithm-efficiency/
├── ch10-relations/
├── ch11-graphs-trees/
└── ch12-automata-regex/