# otto-sandbox

A private, throwaway sandbox for **Otto**, the fleet's coding agent. It exists so the
build pipeline (clone the code, build a change in an isolated worktree, verify it, open a
pull request) has real code to work on. Nothing here is production code; it is safe to break.

## Project

A tiny, dependency-free Python calculator (`calculator.py`) with a unit-test suite
(`test_calculator.py`).

## Verify

```
python3 -m unittest -v
```
