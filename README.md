# HENNGE Backend Challenge — Python Solution

This folder contains a Python solution for Mission 1 and a sample test file.

## Files

- `main.py` — the submission source file. This is the **only file** to publish in your GitHub Secret Gist.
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

## Important submission instructions

The challenge requires a single source file named `main.py` for the Python submission.

When creating the GitHub Gist:

1. Open https://gist.github.com/
2. Add only `main.py`.
3. Choose **Create secret gist**, not public gist.
4. Copy the resulting Gist URL for Mission 3.

Do not upload this README, test file, submission helper, email address, TOTP, or credentials to the Gist.

A GitHub Secret Gist is unlisted, not access-controlled: anyone with its URL can view it.

## Mission 3 reminder

The challenge submission requires an HTTP Basic Authorization header whose password is a 10-digit TOTP generated using HMAC-SHA-512, a 30-second time step, and the ASCII secret:

`<contact_email>HENNGECHALLENGE004`

Keep the contact email consistent between the JSON body and Basic Authentication username. Generate the TOTP immediately before sending the POST request because it changes every 30 seconds. Never publish the TOTP or credentials.
