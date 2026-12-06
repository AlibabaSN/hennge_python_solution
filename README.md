# HENNGE Backend Challenge — Python Solution

This folder contains a Python solution for Mission 1 and a sample test file.

## Files

- `main.py` — the Mission 1 Python solution.
- `tests/sample_input.txt` — sample input from the challenge.
- `README.md` — explanation and instructions.

## Requirements

- Python 3.13 or newer (the solution uses only the Python standard library).
- Input must follow the challenge's stated line format: one line for `N`, then two lines per test case (`X`, followed by the integer sequence).

## Mission 1 logic

For each test case:

1. Read the expected count `X`.
2. Read the integer sequence from the next line.
3. If the number of supplied integers is not equal to `X`, append `-1`.
4. Otherwise, sum the fourth powers of all integers that are zero or negative:

   `sum(y ** 4 for each y where y <= 0)`

   The implementation uses `filter`, `map`, and `sum` rather than a `for`/`while` loop or a comprehension.

The program reads all standard input before writing any output. It uses recursion to process the test cases and declares no global variables.

## Run

From this folder:

```bash
python main.py < tests/sample_input.txt
```

Expected output:

```text
1
11250
```
