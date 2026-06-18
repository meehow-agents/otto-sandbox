# otto-sandbox

A private, throwaway sandbox for **Otto**, the fleet's coding agent. It exists so the
build pipeline (clone the code, build a change in an isolated worktree, verify it, open a
pull request) has real code to work on. Nothing here is production code; it is safe to break.

## Project

A tiny, dependency-free Python calculator (`calculator.py`) with a unit-test suite
(`test_calculator.py`).

`calculator.py` exposes:

- Backward-compatible module-level helpers: `add(a, b)` and `subtract(a, b)`.
- A `Calculator` class with a running `value`, chainable arithmetic
  (`add`/`subtract`/`multiply`/`divide`, each returns `self`), memory
  (`store`/`recall`/`clear`, with `clear_memory` as an alias), and a protected
  operation `history` (returns a copy of immutable entries; `clear_history`
  resets it). Dividing by zero raises `ZeroDivisionError` and leaves the value
  and history unchanged.

## Verify

```
python3 -m unittest -v
```
