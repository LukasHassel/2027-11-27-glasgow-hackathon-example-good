# Deep Sum of a Nested List — good example

Standalone example repository for Graide's built-in **Recursion: Deep Sum** template.

## Task

Write a recursive function `deep_sum(data)` that returns the sum of all integers in a list of integers and/or nested lists, at any depth. Do not use built-in flattening functions or `eval()`/`str()` string-parsing tricks.

```python
deep_sum([1, 2, 3])                  # 6
deep_sum([1, [2, 3], [4, [5]]])      # 15
deep_sum([[], [1, []], [[[-2]]]])    # -1
deep_sum([])                         # 0
```

The optional medium twist is `depth_weighted_sum(data, depth=1)`, which multiplies each integer by its nesting depth.

## What this example demonstrates

`deep_sum.py` uses explicit base cases, a uniform recursive step, propagated return values, no global state, and no mutation of the caller's list. It also includes the pure head/tail variant and the optional depth-weighted twist.

`tests/test_deep_sum.py` contains the reference edge cases and the non-mutation check.

## Local check

Install pytest if needed, then run:

```bash
python -m pip install pytest
python -m pytest -q
```
