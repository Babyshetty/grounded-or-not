# grounded-or-not

A small, offline Python CLI that compares sentence claims with policy lines.
It requires Python 3 and has no external dependencies.

## Run

From this directory:

```sh
python grounded_or_not.py examples/policy.txt examples/supported.txt
```

Replace either file with your own UTF-8 text. Put each policy statement on its own line.
The other editable answers are `examples/unsupported.txt` and
`examples/partly_supported.txt`.

Each claim is compared with every policy line using distinct words and numbers,
ignoring a small list of common words. The line with the most overlap is shown.
All claim tokens present means supported, some means partly supported, and
none means not supported. Ties use the first line.

## Tests

```sh
python -m unittest
```

## Limitation

Word overlap cannot establish meaning or detect contradictions reliably.
For example, a negated statement can receive a supported verdict.
