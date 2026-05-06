# obelisk

`obelisk` is a compact Python repository for observability, centered on this goal: Build local trace reducers with span joins, service maps, and incident slices.

## Why It Exists

I want this repository to be useful as a quick reading exercise: fixtures first, implementation second, verifier last.

## Obelisk Review Notes

The first comparison I would make is `signal loss` against `incident shape` because it shows where the rule is most opinionated.

## Features

- `fixtures/domain_review.csv` adds cases for span volume and latency skew.
- `metadata/domain-review.json` records the same cases in structured form.
- `config/review-profile.json` captures the read order and the two review questions.
- `examples/obelisk-walkthrough.md` walks through the case spread.
- The Python code includes a review path for `signal loss` and `incident shape`.
- `docs/field-notes.md` explains the strongest and weakest cases.

## Architecture Notes

The repository has two validation layers: the original compact policy fixture and the domain review fixture. They are separate so one can change without hiding failures in the other.

The Python addition stays small enough to inspect in one sitting.

## Usage

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## Tests

The same command runs the local verification path. The highest-scoring domain case is `edge` at 222, which lands in `ship`. The most cautious case is `recovery` at 128, which lands in `watch`.

## Limitations And Roadmap

The fixture set is small enough to audit by hand. The next useful expansion is malformed input coverage, not extra surface area.
