
# Tech Interview Prep: Merging Customer Data for Market Analysis

## Overview
This project solves a common data analytics interview problem: merging two sorted arrays of customer data into a single sorted dataset **in-place**.

The task simulates combining customer records from different sources while maintaining sorted order.

---

## Problem Statement
You are given two sorted integer arrays:
- `customerData1` of length `m + n`
- `customerData2` of length `n`

`customerData1` contains `m` valid entries followed by `n` zeros as placeholders. Your goal is to merge `customerData2` into `customerData1` so that the final array is sorted in non‑decreasing order.

### Example
```
Input:  customerData1 = [101, 104, 107, 0, 0, 0], m = 3
        customerData2 = [102, 105, 108], n = 3
Output: [101, 102, 104, 105, 107, 108]
```

---

## Solution Approach
The optimal solution uses a **three‑pointer technique**, filling from the end of `customerData1` to avoid overwriting valid data.

### Time Complexity
`O(m + n)` — each element is processed once.

### Space Complexity
`O(1)` — performed completely in‑place.

---

## Quickstart
Run the demo (prints a merged example):

```powershell
& .venv\Scripts\Activate.ps1
python src/merge.py
```

Run the unit tests (from repository root):

```powershell
& .venv\Scripts\Activate.ps1
python -m unittest discover -s tests -p "tests.py" -v
```

## Unit Tests
The project includes:
- **3 normal test cases**
# Merging Customer Data for Market Analysis

A small Python project demonstrating an in-place merge of two sorted arrays. This repository provides a concise implementation, a runnable demo, and unit tests.

What this repo contains
- `src/merge.py` — merge implementation and a small demo (`if __name__ == "__main__"`).
- `tests/tests.py` — unit tests using `unittest`.
- `README.md` — this file.

Why this matters
Merging two sorted datasets in-place is a common low-level operation useful when combining streams of pre-sorted records (e.g., time-series customer events) without allocating extra memory.

Algorithm summary
- Approach: three-pointer backwards merge. Place the largest of the remaining heads at the end of the destination array and move pointers left.
- Time: `O(m + n)`
- Space: `O(1)` (in-place)

Usage

1. Activate the project's virtual environment (PowerShell):

```powershell
& .venv\Scripts\Activate.ps1
```

2. Run the demo to see a sample merge output:

```powershell
python src/merge.py
```

3. Run the unit tests from the repository root:

```powershell
python -m unittest discover -s tests -p "tests.py" -v
```

API

Function: `merge(customerData1, m, customerData2, n)`

- `customerData1` (list[int]): destination list with length `m + n`. It contains `m` valid sorted items followed by `n` slots (commonly zeros) for merging.
- `m` (int): number of valid elements at the start of `customerData1`.
- `customerData2` (list[int]): source list with `n` sorted items.
- `n` (int): number of items in `customerData2`.

Behavior: Modifies `customerData1` in-place so that the first `m + n` positions are a merged sorted sequence.

Example

```python
arr1 = [101, 104, 107, 0, 0, 0]
arr2 = [102, 105, 108]
merge(arr1, 3, arr2, 3)
print(arr1)  # [101, 102, 104, 105, 107, 108]
```

Notes about recent changes
- Tests now import from `src` by adjusting `sys.path` in [tests/tests.py](tests/tests.py).
- `src/merge.py` includes a `main()` demo and `if __name__ == "__main__"` guard for quick manual runs.

Contributing

- Open an issue or PR with improvements or additional test cases.

License

- MIT


